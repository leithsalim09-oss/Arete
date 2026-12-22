"""Two-table scenarios for the SQL questions (Component 2 always prints two small tables, docs/cs-c2-replication.md).
None of them is a real paper's context. Dates are written dd/mm/yyyy as on the papers; t_sql.py checks every query
on SQLite. Each scenario lists the asks it supports; t_sql.py turns them into exam blocks and skill drills.

Field tuple: (name, SQL type for the model CREATE TABLE answer). Ask tuples are read by t_sql.py:
  order:   (fields, by, desc, what)                      "output the A and B of all <what> in ... order of <by>"
  text:    (fields, field, value, phrase)                 "output the A and B of all <phrase>"
  num:     (table, fields, field, op, value, phrase)
  range:   (fields, datefield, (year, month), numfield, op, value, phrase)
  sub:     (pfields, cond_sql, phrase)                    parent rows whose key is IN a child sub query
  join:    (fields, cond_sql, phrase)                     child and parent fields together, WHERE join
  insert:  (table, values, sentence)
  update:  (table, field, value, keyfield, key, sentence)
  all:     (table, cond_sql, phrase)                      "where all the data is required"
  new:     (table, fields, rows, pk, sentence)            a third table to CREATE from example rows (Boolean etc)
"""

C = []

C.append(dict(
    id='music', intro='A music school uses a relational database to store details of its pupils and the lessons they have booked.',
    P=('PUPIL', [('PupilID', 'INT'), ('Surname', 'VARCHAR(20)'), ('Forename', 'VARCHAR(20)'), ('Instrument', 'VARCHAR(15)'), ('Grade', 'INT')], 'PupilID',
       [(1041, 'Hughes', 'Amira', 'Violin', 5), (1042, 'Okafor', 'Daniel', 'Piano', 3), (1043, 'Bevan', 'Cerys', 'Cello', 6), (1044, 'Patel', 'Ravi', 'Piano', 2)]),
    K=('LESSON', [('LessonID', 'CHAR(6)'), ('PupilID', 'INT'), ('LessonDate', 'DATE'), ('Minutes', 'INT'), ('Fee', 'NUMERIC(5,2)')], 'LessonID', 'PupilID',
       [('L00317', 1042, '2027-03-02', 30, 18.50), ('L00318', 1043, '2027-03-02', 60, 34.00), ('L00319', 1041, '2027-03-09', 45, 26.00), ('L00320', 1042, '2027-04-06', 30, 18.50), ('L00321', 1044, '2027-04-13', 60, 34.00)]),
    money='Fee',
    asks=dict(
        order=(['Surname', 'Instrument'], 'Surname', False, 'pupils'),
        text=(['Forename', 'Surname'], 'Instrument', 'Piano', 'pupils who play the piano'),
        num=('PUPIL', ['PupilID', 'Surname'], 'Grade', '>=', 5, 'pupils who have reached grade 5 or above'),
        range=(['LessonID', 'PupilID'], 'LessonDate', (2027, 3), 'Minutes', '>=', 45, 'lessons in March 2027 that last 45 minutes or more'),
        sub=(['Forename', 'Surname'], "LessonDate = '06/04/2027'", 'pupils who had a lesson on 6 April 2027'),
        join=(['LessonID', 'Surname', 'Fee'], 'Fee > 30', 'lessons costing more than £30, together with the surname of the pupil'),
        insert=('LESSON', ('L00322', 1043, '2027-04-20', 45, 26.00), 'Cerys Bevan (pupil 1043) has booked a 45 minute lesson on 20 April 2027 costing £26.00. The lesson has the ID L00322.'),
        update=('PUPIL', 'Grade', 4, 'PupilID', 1042, 'Daniel Okafor (pupil 1042) has passed his grade 3 exam and is now working at grade 4.'),
        all=('LESSON', 'PupilID = 1042', 'all lessons booked by pupil 1042'),
        new=('TEACHER', [('TeacherID', 'CHAR(4)'), ('TeacherName', 'VARCHAR(30)'), ('HourlyRate', 'NUMERIC(5,2)'), ('DBSChecked', 'BOOLEAN')], [('T007', 'Gwen Pryce', 36.50, 'TRUE'), ('T012', 'Marek Nowak', 32.00, 'FALSE')], 'TeacherID', 'The school now wants to store details of its teachers in a table called TEACHER.'),
    )))

C.append(dict(
    id='vets', intro='A veterinary surgery stores details of the animals it treats and their appointments in a relational database.',
    P=('ANIMAL', [('AnimalID', 'CHAR(5)'), ('AnimalName', 'VARCHAR(20)'), ('Species', 'VARCHAR(15)'), ('OwnerSurname', 'VARCHAR(25)'), ('YearOfBirth', 'INT')], 'AnimalID',
       [('A2210', 'Bramble', 'Rabbit', 'Lloyd', 2023), ('A2211', 'Max', 'Dog', 'Kowalski', 2018), ('A2212', 'Pepper', 'Cat', 'Ahmed', 2020), ('A2213', 'Bonnie', 'Dog', 'Lloyd', 2025)]),
    K=('APPOINTMENT', [('ApptNo', 'INT'), ('AnimalID', 'CHAR(5)'), ('ApptDate', 'DATE'), ('Vet', 'VARCHAR(20)'), ('Charge', 'NUMERIC(6,2)')], 'ApptNo', 'AnimalID',
       [(5501, 'A2211', '2027-05-04', 'Rees', 48.00), (5502, 'A2210', '2027-05-04', 'Shah', 35.50), (5503, 'A2213', '2027-05-18', 'Rees', 112.75), (5504, 'A2212', '2027-06-01', 'Shah', 35.50), (5505, 'A2211', '2027-06-15', 'Shah', 64.20)]),
    money='Charge',
    asks=dict(
        order=(['AnimalName', 'Species'], 'YearOfBirth', False, 'animals'),
        text=(['AnimalName', 'OwnerSurname'], 'Species', 'Dog', 'animals that are dogs'),
        num=('APPOINTMENT', ['ApptNo', 'AnimalID'], 'Charge', '>', 50, 'appointments with a charge of more than £50'),
        range=(['ApptNo', 'Vet'], 'ApptDate', (2027, 5), 'Charge', '<', 100, 'appointments in May 2027 with a charge of less than £100'),
        sub=(['AnimalName', 'OwnerSurname'], "Vet = 'Shah'", 'animals that have had an appointment with the vet Shah'),
        join=(['ApptDate', 'AnimalName', 'Charge'], "Vet = 'Rees'", "appointments with the vet Rees, together with the name of the animal"),
        insert=('APPOINTMENT', (5506, 'A2212', '2027-06-22', 'Rees', 48.00), "Pepper (animal A2212) has an appointment with the vet Rees on 22 June 2027. The charge is £48.00 and the appointment number is 5506."),
        update=('APPOINTMENT', 'Charge', 58.40, 'ApptNo', 5505, 'The charge for appointment 5505 was entered incorrectly. It should be £58.40.'),
        all=('ANIMAL', "OwnerSurname = 'Lloyd'", "all animals owned by the Lloyd family"),
        new=('MEDICINE', [('MedicineCode', 'CHAR(6)'), ('MedicineName', 'VARCHAR(30)'), ('PricePerDose', 'NUMERIC(5,2)'), ('PrescriptionOnly', 'BOOLEAN')], [('MED104', 'Wormer tablet', 4.25, 'FALSE'), ('MED221', 'Antibiotic', 9.80, 'TRUE')], 'MedicineCode', 'The surgery now wants to record the medicines it sells in a table called MEDICINE.'),
    )))

C.append(dict(
    id='bikes', intro='A cycle hire company keeps details of its bikes and every hire in a relational database.',
    P=('BIKE', [('BikeID', 'CHAR(4)'), ('BikeType', 'VARCHAR(15)'), ('FrameSize', 'INT'), ('DailyRate', 'NUMERIC(5,2)'), ('Depot', 'VARCHAR(20)')], 'BikeID',
       [('B101', 'Mountain', 18, 25.00, 'Bala'), ('B102', 'Electric', 17, 40.00, 'Bala'), ('B103', 'Hybrid', 19, 20.00, 'Dolgellau'), ('B104', 'Electric', 19, 40.00, 'Dolgellau')]),
    K=('HIRE', [('HireNo', 'INT'), ('BikeID', 'CHAR(4)'), ('CustomerName', 'VARCHAR(30)'), ('StartDate', 'DATE'), ('Days', 'INT')], 'HireNo', 'BikeID',
       [(880, 'B102', 'J Morgan', '2027-07-03', 2), (881, 'B101', 'S Ellis', '2027-07-05', 5), (882, 'B104', 'P Okoro', '2027-07-19', 1), (883, 'B103', 'A Haddad', '2027-08-02', 3), (884, 'B102', 'L Turner', '2027-08-09', 4)]),
    money='DailyRate',
    asks=dict(
        order=(['BikeID', 'BikeType'], 'DailyRate', True, 'bikes'),
        text=(['BikeID', 'FrameSize'], 'Depot', 'Dolgellau', 'bikes kept at the Dolgellau depot'),
        num=('HIRE', ['HireNo', 'CustomerName'], 'Days', '>=', 3, 'hires that lasted 3 days or more'),
        range=(['HireNo', 'BikeID'], 'StartDate', (2027, 7), 'Days', '<', 3, 'hires that started in July 2027 and lasted fewer than 3 days'),
        sub=(['BikeID', 'BikeType'], "CustomerName = 'S Ellis'", 'bikes that have been hired by S Ellis'),
        join=(['HireNo', 'BikeType', 'Days'], "Depot = 'Bala'", 'hires of bikes kept at the Bala depot, together with the type of bike'),
        insert=('HIRE', (885, 'B103', 'R Price', '2027-08-16', 2), 'R Price hired bike B103 for 2 days starting on 16 August 2027. This is hire number 885.'),
        update=('BIKE', 'DailyRate', 45.00, 'BikeID', 'B104', 'The daily rate for bike B104 has risen to £45.00.'),
        all=('HIRE', "BikeID = 'B102'", 'all hires of bike B102'),
        new=('HELMET', [('HelmetNo', 'INT'), ('HelmetSize', 'CHAR(1)'), ('Colour', 'VARCHAR(10)'), ('SafetyChecked', 'BOOLEAN')], [(31, 'M', 'Blue', 'TRUE'), (32, 'L', 'Red', 'FALSE')], 'HelmetNo', 'The company also lends helmets and wants to store them in a table called HELMET.'),
    )))

C.append(dict(
    id='library', intro='A town library stores details of its books and loans in a relational database.',
    P=('BOOK', [('ISBN', 'CHAR(13)'), ('Title', 'VARCHAR(40)'), ('Author', 'VARCHAR(30)'), ('Genre', 'VARCHAR(15)'), ('Pages', 'INT')], 'ISBN',
       [('9780141439518', 'The Lighthouse Keeper', 'M Rowe', 'Fiction', 312), ('9781408855652', 'Coding for Beginners', 'T Ansah', 'Computing', 208), ('9780007525492', 'Mountain Walks', 'E Vaughan', 'Travel', 176), ('9781526634252', 'Cold Water', 'M Rowe', 'Crime', 384)]),
    K=('LOAN', [('LoanID', 'INT'), ('ISBN', 'CHAR(13)'), ('MemberNo', 'CHAR(6)'), ('DateOut', 'DATE'), ('FineDue', 'NUMERIC(5,2)')], 'LoanID', 'ISBN',
       [(3301, '9781408855652', 'M10422', '2027-01-05', 0.00), (3302, '9780141439518', 'M10388', '2027-01-12', 1.20), (3303, '9781526634252', 'M10422', '2027-02-02', 0.00), (3304, '9780007525492', 'M10511', '2027-02-09', 2.40), (3305, '9780141439518', 'M10511', '2027-02-23', 0.60)]),
    money='FineDue',
    asks=dict(
        order=(['Title', 'Author'], 'Title', False, 'books'),
        text=(['Title', 'Pages'], 'Author', 'M Rowe', 'books written by M Rowe'),
        num=('BOOK', ['Title', 'Genre'], 'Pages', '<', 250, 'books with fewer than 250 pages'),
        range=(['LoanID', 'MemberNo'], 'DateOut', (2027, 2), 'FineDue', '>', 0, 'loans made in February 2027 that have a fine due'),
        sub=(['Title', 'Author'], "MemberNo = 'M10511'", 'books that have been borrowed by member M10511'),
        join=(['LoanID', 'Title', 'DateOut'], "MemberNo = 'M10422'", 'loans to member M10422, together with the title of each book'),
        insert=('LOAN', (3306, '9781408855652', 'M10388', '2027-03-01', 0.00), 'Member M10388 borrowed Coding for Beginners (ISBN 9781408855652) on 1 March 2027. The loan ID is 3306 and no fine is due.'),
        update=('LOAN', 'FineDue', 0.00, 'LoanID', 3304, 'The fine on loan 3304 has been paid, so the fine due is now £0.00.'),
        all=('LOAN', "ISBN = '9780141439518'", 'all loans of The Lighthouse Keeper (ISBN 9780141439518)'),
        new=('MEMBER', [('MemberNo', 'CHAR(6)'), ('MemberName', 'VARCHAR(30)'), ('Postcode', 'VARCHAR(8)'), ('Junior', 'BOOLEAN')], [('M10388', 'Aled Jenkins', 'SA31 1AB', 'FALSE'), ('M10422', 'Nia Edwards', 'SA33 4DT', 'TRUE')], 'MemberNo', 'The library now wants to store details of its members in a table called MEMBER.'),
    )))

C.append(dict(
    id='cinema', intro='An independent cinema stores details of the films it shows and each screening in a relational database.',
    P=('FILM', [('FilmID', 'CHAR(4)'), ('Title', 'VARCHAR(40)'), ('Certificate', 'CHAR(3)'), ('RunningTime', 'INT'), ('Language', 'VARCHAR(15)')], 'FilmID',
       [('F501', 'Northern Lights', 'PG', 104, 'English'), ('F502', 'The Long Road', '15', 131, 'Welsh'), ('F503', 'Paper Planes', 'U', 92, 'English'), ('F504', 'Night Market', '12A', 118, 'Korean')]),
    K=('SCREENING', [('ScreeningID', 'INT'), ('FilmID', 'CHAR(4)'), ('ScreenDate', 'DATE'), ('Screen', 'INT'), ('TicketPrice', 'NUMERIC(4,2)')], 'ScreeningID', 'FilmID',
       [(7001, 'F503', '2027-10-02', 1, 6.50), (7002, 'F502', '2027-10-02', 2, 8.75), (7003, 'F501', '2027-10-16', 1, 7.25), (7004, 'F504', '2027-10-23', 2, 8.75), (7005, 'F503', '2027-11-06', 2, 6.50)]),
    money='TicketPrice',
    asks=dict(
        order=(['Title', 'Certificate'], 'RunningTime', True, 'films'),
        text=(['Title', 'RunningTime'], 'Language', 'English', 'films in English'),
        num=('FILM', ['FilmID', 'Title'], 'RunningTime', '>', 110, 'films with a running time of more than 110 minutes'),
        range=(['ScreeningID', 'FilmID'], 'ScreenDate', (2027, 10), 'Screen', '=', 2, 'screenings in October 2027 in screen 2'),
        sub=(['Title', 'Language'], 'TicketPrice > 8', 'films that have a screening with a ticket price of more than £8'),
        join=(['ScreenDate', 'Title', 'Screen'], "ScreenDate = '02/10/2027'", 'screenings on 2 October 2027, together with the title of each film'),
        insert=('SCREENING', (7006, 'F504', '2027-11-13', 1, 8.75), 'Night Market (film F504) will be shown in screen 1 on 13 November 2027 with tickets at £8.75. The screening ID is 7006.'),
        update=('FILM', 'Certificate', '12A', 'FilmID', 'F501', 'The certificate of Northern Lights (film F501) has been changed to 12A.'),
        all=('SCREENING', "FilmID = 'F503'", 'all screenings of Paper Planes (film F503)'),
        new=('USHER', [('UsherID', 'INT'), ('UsherName', 'VARCHAR(30)'), ('HourlyPay', 'NUMERIC(5,2)'), ('FirstAider', 'BOOLEAN')], [(14, 'Owain Thomas', 11.44, 'TRUE'), (15, 'Leah Grant', 11.44, 'FALSE')], 'UsherID', 'The cinema now wants to store details of its ushers in a table called USHER.'),
    )))

C.append(dict(
    id='garden', intro='A garden centre takes online orders for plants and stores them in a relational database.',
    P=('PLANT', [('PlantCode', 'CHAR(5)'), ('PlantName', 'VARCHAR(30)'), ('Category', 'VARCHAR(15)'), ('Price', 'NUMERIC(5,2)'), ('InStock', 'INT')], 'PlantCode',
       [('P0310', 'Lavender', 'Shrub', 6.99, 40), ('P0311', 'Foxglove', 'Perennial', 4.50, 12), ('P0312', 'Japanese Maple', 'Tree', 34.99, 3), ('P0313', 'Hosta', 'Perennial', 7.25, 0)]),
    K=('PLANTORDER', [('OrderNo', 'INT'), ('PlantCode', 'CHAR(5)'), ('OrderDate', 'DATE'), ('Quantity', 'INT'), ('Delivery', 'VARCHAR(10)')], 'OrderNo', 'PlantCode',
       [(22101, 'P0310', '2027-04-03', 6, 'Courier'), (22102, 'P0312', '2027-04-10', 1, 'Collect'), (22103, 'P0311', '2027-04-24', 10, 'Courier'), (22104, 'P0310', '2027-05-01', 3, 'Collect'), (22105, 'P0313', '2027-05-08', 4, 'Courier')]),
    money='Price',
    asks=dict(
        order=(['PlantName', 'Price'], 'PlantName', False, 'plants'),
        text=(['PlantName', 'Price'], 'Category', 'Perennial', 'perennial plants'),
        num=('PLANT', ['PlantCode', 'PlantName'], 'InStock', '<', 5, 'plants with fewer than 5 in stock'),
        range=(['OrderNo', 'PlantCode'], 'OrderDate', (2027, 4), 'Quantity', '>=', 5, 'orders placed in April 2027 for 5 or more plants'),
        sub=(['PlantName', 'Category'], "Delivery = 'Collect'", 'plants that have been ordered for collection'),
        join=(['OrderNo', 'PlantName', 'Quantity'], "Delivery = 'Courier'", 'orders sent by courier, together with the name of the plant'),
        insert=('PLANTORDER', (22106, 'P0311', '2027-05-15', 8, 'Courier'), 'An order for 8 foxgloves (plant P0311) was placed on 15 May 2027 for courier delivery. The order number is 22106.'),
        update=('PLANT', 'InStock', 25, 'PlantCode', 'P0313', 'A delivery of hostas (plant P0313) has arrived, so there are now 25 in stock.'),
        all=('PLANTORDER', "PlantCode = 'P0310'", 'all orders for lavender (plant P0310)'),
        new=('SUPPLIER', [('SupplierID', 'CHAR(3)'), ('SupplierName', 'VARCHAR(30)'), ('MinimumOrder', 'NUMERIC(6,2)'), ('Organic', 'BOOLEAN')], [('S04', 'Greenfield Nurseries', 150.00, 'TRUE'), ('S09', 'Valley Growers', 80.00, 'FALSE')], 'SupplierID', 'The garden centre now wants to store details of its suppliers in a table called SUPPLIER.'),
    )))

C.append(dict(
    id='driving', intro='A driving school uses a relational database to store details of its learners and their lessons.',
    P=('LEARNER', [('LearnerID', 'INT'), ('FirstName', 'VARCHAR(20)'), ('LastName', 'VARCHAR(20)'), ('Town', 'VARCHAR(20)'), ('TheoryPassed', 'BOOLEAN')], 'LearnerID',
       [(301, 'Ffion', 'Davies', 'Neath', 'TRUE'), (302, 'Kofi', 'Mensah', 'Swansea', 'FALSE'), (303, 'Ellie', 'Watts', 'Neath', 'TRUE'), (304, 'Sam', 'Iqbal', 'Port Talbot', 'FALSE')]),
    K=('DRIVINGLESSON', [('LessonNo', 'INT'), ('LearnerID', 'INT'), ('LessonDate', 'DATE'), ('Hours', 'NUMERIC(3,1)'), ('Instructor', 'VARCHAR(20)')], 'LessonNo', 'LearnerID',
       [(9101, 301, '2027-09-06', 1.5, 'Morris'), (9102, 302, '2027-09-07', 1.0, 'Hale'), (9103, 303, '2027-09-20', 2.0, 'Morris'), (9104, 301, '2027-10-04', 2.0, 'Hale'), (9105, 304, '2027-10-11', 1.0, 'Morris')]),
    money=None,
    asks=dict(
        order=(['FirstName', 'LastName'], 'LastName', False, 'learners'),
        text=(['FirstName', 'LastName'], 'Town', 'Neath', 'learners who live in Neath'),
        num=('DRIVINGLESSON', ['LessonNo', 'LearnerID'], 'Hours', '>', 1, 'lessons that lasted more than 1 hour'),
        range=(['LessonNo', 'LearnerID'], 'LessonDate', (2027, 9), 'Hours', '>=', 1.5, 'lessons in September 2027 that lasted 1.5 hours or more'),
        sub=(['FirstName', 'LastName'], "Instructor = 'Hale'", 'learners who have had a lesson with the instructor Hale'),
        join=(['LessonDate', 'LastName', 'Hours'], "Instructor = 'Morris'", 'lessons taught by Morris, together with the last name of the learner'),
        insert=('DRIVINGLESSON', (9106, 302, '2027-10-18', 2.0, 'Hale'), 'Kofi Mensah (learner 302) has booked a 2 hour lesson with Hale on 18 October 2027. The lesson number is 9106.'),
        update=('LEARNER', 'TheoryPassed', 'TRUE', 'LearnerID', 302, 'Kofi Mensah (learner 302) has now passed his theory test.'),
        all=('DRIVINGLESSON', 'LearnerID = 301', 'all lessons taken by learner 301'),
        new=('CAR', [('Registration', 'VARCHAR(8)'), ('Model', 'VARCHAR(20)'), ('Mileage', 'INT'), ('DualControls', 'BOOLEAN')], [('CX24 PLT', 'Hatchback', 18250, 'TRUE'), ('CY73 RDW', 'Saloon', 40310, 'TRUE')], 'Registration', 'The school now wants to store details of its cars in a table called CAR.'),
    )))

C.append(dict(
    id='gym', intro='A leisure centre stores details of its members and their fitness class bookings in a relational database.',
    P=('MEMBER', [('MemberID', 'CHAR(5)'), ('MemberName', 'VARCHAR(30)'), ('MembershipType', 'VARCHAR(10)'), ('JoinYear', 'INT'), ('MonthlyFee', 'NUMERIC(5,2)')], 'MemberID',
       [('G0071', 'Hana Begum', 'Peak', 2022, 32.00), ('G0072', 'Tomos Rhys', 'Off-peak', 2025, 21.50), ('G0073', 'Lucy Fox', 'Peak', 2019, 32.00), ('G0074', 'Arjun Nair', 'Student', 2026, 15.00)]),
    K=('CLASSBOOKING', [('BookingID', 'INT'), ('MemberID', 'CHAR(5)'), ('ClassName', 'VARCHAR(20)'), ('ClassDate', 'DATE'), ('Places', 'INT')], 'BookingID', 'MemberID',
       [(4401, 'G0073', 'Spin', '2027-01-11', 1), (4402, 'G0071', 'Yoga', '2027-01-11', 2), (4403, 'G0074', 'Spin', '2027-01-25', 1), (4404, 'G0072', 'Pilates', '2027-02-01', 1), (4405, 'G0073', 'Yoga', '2027-02-08', 2)]),
    money='MonthlyFee',
    asks=dict(
        order=(['MemberName', 'JoinYear'], 'JoinYear', False, 'members'),
        text=(['MemberID', 'MemberName'], 'MembershipType', 'Peak', 'members with Peak membership'),
        num=('MEMBER', ['MemberName', 'MembershipType'], 'MonthlyFee', '<', 25, 'members who pay less than £25 a month'),
        range=(['BookingID', 'MemberID'], 'ClassDate', (2027, 1), 'Places', '=', 1, 'bookings for a single place on classes in January 2027'),
        sub=(['MemberName', 'MembershipType'], "ClassName = 'Yoga'", 'members who have booked a Yoga class'),
        join=(['ClassDate', 'MemberName', 'ClassName'], "ClassName = 'Spin'", 'Spin class bookings, together with the name of the member'),
        insert=('CLASSBOOKING', (4406, 'G0074', 'Pilates', '2027-02-15', 1), 'Arjun Nair (member G0074) has booked one place on the Pilates class on 15 February 2027. The booking ID is 4406.'),
        update=('MEMBER', 'MembershipType', 'Peak', 'MemberID', 'G0072', 'Tomos Rhys (member G0072) has upgraded from Off-peak to Peak membership.'),
        all=('CLASSBOOKING', "MemberID = 'G0073'", 'all bookings made by member G0073'),
        new=('LOCKER', [('LockerNo', 'INT'), ('Location', 'VARCHAR(15)'), ('RentPerMonth', 'NUMERIC(4,2)'), ('Available', 'BOOLEAN')], [(12, 'Pool', 4.00, 'TRUE'), (13, 'Gym floor', 3.50, 'FALSE')], 'LockerNo', 'The centre now rents out lockers and wants to store them in a table called LOCKER.'),
    )))

C.append(dict(
    id='garage', intro='A car repair garage stores details of customers\' vehicles and the services carried out in a relational database.',
    P=('VEHICLE', [('Registration', 'VARCHAR(8)'), ('Make', 'VARCHAR(15)'), ('OwnerName', 'VARCHAR(30)'), ('FuelType', 'VARCHAR(10)'), ('YearRegistered', 'INT')], 'Registration',
       [('CA19 KTE', 'Ford', 'D Jones', 'Petrol', 2019), ('CF71 MWB', 'Kia', 'R Akhtar', 'Electric', 2021), ('WR66 HJN', 'Vauxhall', 'S Price', 'Diesel', 2016), ('CU23 LPD', 'Toyota', 'D Jones', 'Hybrid', 2023)]),
    K=('SERVICE', [('JobNo', 'INT'), ('Registration', 'VARCHAR(8)'), ('ServiceDate', 'DATE'), ('Mechanic', 'VARCHAR(20)'), ('Cost', 'NUMERIC(7,2)')], 'JobNo', 'Registration',
       [(1201, 'WR66 HJN', '2027-03-08', 'Bryn', 189.99), (1202, 'CA19 KTE', '2027-03-15', 'Asha', 145.00), (1203, 'CF71 MWB', '2027-03-29', 'Asha', 95.50), (1204, 'CU23 LPD', '2027-04-12', 'Bryn', 145.00), (1205, 'WR66 HJN', '2027-04-26', 'Bryn', 612.40)]),
    money='Cost',
    asks=dict(
        order=(['Registration', 'Make'], 'YearRegistered', True, 'vehicles'),
        text=(['Registration', 'Make'], 'OwnerName', 'D Jones', 'vehicles owned by D Jones'),
        num=('SERVICE', ['JobNo', 'Registration'], 'Cost', '>', 150, 'services costing more than £150'),
        range=(['JobNo', 'Registration'], 'ServiceDate', (2027, 3), 'Cost', '<', 150, 'services in March 2027 costing less than £150'),
        sub=(['Registration', 'OwnerName'], "Mechanic = 'Asha'", 'vehicles serviced by the mechanic Asha'),
        join=(['JobNo', 'Make', 'Cost'], "Mechanic = 'Bryn'", 'services carried out by Bryn, together with the make of the vehicle'),
        insert=('SERVICE', (1206, 'CF71 MWB', '2027-05-10', 'Bryn', 120.00), 'Bryn serviced vehicle CF71 MWB on 10 May 2027 at a cost of £120.00. The job number is 1206.'),
        update=('VEHICLE', 'OwnerName', 'T Ward', 'Registration', 'WR66 HJN', 'Vehicle WR66 HJN has been sold to T Ward.'),
        all=('SERVICE', "Registration = 'WR66 HJN'", 'all services on vehicle WR66 HJN'),
        new=('PART', [('PartNo', 'CHAR(7)'), ('Description', 'VARCHAR(30)'), ('UnitPrice', 'NUMERIC(6,2)'), ('Reconditioned', 'BOOLEAN')], [('BRK2041', 'Front brake pads', 38.99, 'FALSE'), ('ALT0712', 'Alternator', 145.00, 'TRUE')], 'PartNo', 'The garage now wants to store details of the parts it keeps in a table called PART.'),
    )))

C.append(dict(
    id='bakery', intro='A bakery takes celebration cake orders and stores them in a relational database.',
    P=('CUSTOMER', [('CustomerID', 'INT'), ('CustomerName', 'VARCHAR(30)'), ('Telephone', 'VARCHAR(13)'), ('Town', 'VARCHAR(20)'), ('LoyaltyPoints', 'INT')], 'CustomerID',
       [(611, 'Bethan Hall', '01970 612904', 'Aberystwyth', 140), (612, 'Yusuf Ali', '01974 202217', 'Aberaeron', 35), (613, 'Grace Lewis', '01970 615533', 'Aberystwyth', 260), (614, 'Iwan Roberts', '01239 711092', 'Cardigan', 0)]),
    K=('CAKEORDER', [('OrderID', 'CHAR(6)'), ('CustomerID', 'INT'), ('CollectionDate', 'DATE'), ('Tiers', 'INT'), ('Price', 'NUMERIC(6,2)')], 'OrderID', 'CustomerID',
       [('CK0901', 613, '2027-06-05', 3, 145.00), ('CK0902', 611, '2027-06-12', 1, 38.50), ('CK0903', 614, '2027-06-26', 2, 72.00), ('CK0904', 613, '2027-07-03', 1, 38.50), ('CK0905', 612, '2027-07-17', 4, 210.00)]),
    money='Price',
    asks=dict(
        order=(['CustomerName', 'LoyaltyPoints'], 'LoyaltyPoints', True, 'customers'),
        text=(['CustomerName', 'Telephone'], 'Town', 'Aberystwyth', 'customers who live in Aberystwyth'),
        num=('CAKEORDER', ['OrderID', 'CustomerID'], 'Tiers', '>=', 2, 'cakes with 2 or more tiers'),
        range=(['OrderID', 'CustomerID'], 'CollectionDate', (2027, 6), 'Price', '<', 100, 'cakes to be collected in June 2027 that cost less than £100'),
        sub=(['CustomerName', 'Town'], 'Price > 100', 'customers who have ordered a cake costing more than £100'),
        join=(['OrderID', 'CustomerName', 'CollectionDate'], 'Tiers = 1', 'one tier cake orders, together with the name of the customer'),
        insert=('CAKEORDER', ('CK0906', 611, '2027-07-24', 2, 72.00), 'Bethan Hall (customer 611) has ordered a 2 tier cake costing £72.00 for collection on 24 July 2027. The order ID is CK0906.'),
        update=('CUSTOMER', 'LoyaltyPoints', 50, 'CustomerID', 614, 'Iwan Roberts (customer 614) has been given 50 loyalty points.'),
        all=('CAKEORDER', 'CustomerID = 613', 'all orders placed by customer 613'),
        new=('INGREDIENT', [('IngredientID', 'CHAR(4)'), ('IngredientName', 'VARCHAR(25)'), ('CostPerKg', 'NUMERIC(5,2)'), ('ContainsNuts', 'BOOLEAN')], [('I017', 'Ground almonds', 11.20, 'TRUE'), ('I022', 'Caster sugar', 1.45, 'FALSE')], 'IngredientID', 'The bakery now wants to record its ingredients in a table called INGREDIENT.'),
    )))

C.append(dict(
    id='studio', intro='A recording studio stores details of the bands that use it and their recording sessions in a relational database.',
    P=('BAND', [('BandID', 'CHAR(3)'), ('BandName', 'VARCHAR(30)'), ('Genre', 'VARCHAR(15)'), ('Members', 'INT'), ('ContactEmail', 'VARCHAR(40)')], 'BandID',
       [('B21', 'The Estuary', 'Indie', 4, 'estuary@mail.example'), ('B22', 'Slate Hearts', 'Rock', 5, 'slate@mail.example'), ('B23', 'Moorland', 'Folk', 3, 'moor@mail.example'), ('B24', 'Neon Tide', 'Electronic', 2, 'neon@mail.example')]),
    K=('RECSESSION', [('SessionID', 'INT'), ('BandID', 'CHAR(3)'), ('SessionDate', 'DATE'), ('Hours', 'INT'), ('Engineer', 'VARCHAR(20)')], 'SessionID', 'BandID',
       [(651, 'B23', '2027-02-06', 4, 'Cai'), (652, 'B21', '2027-02-13', 8, 'Mira'), (653, 'B22', '2027-02-20', 6, 'Cai'), (654, 'B24', '2027-03-06', 3, 'Mira'), (655, 'B21', '2027-03-13', 5, 'Cai')]),
    money=None,
    asks=dict(
        order=(['BandName', 'Genre'], 'BandName', False, 'bands'),
        text=(['BandName', 'ContactEmail'], 'Genre', 'Folk', 'folk bands'),
        num=('BAND', ['BandID', 'BandName'], 'Members', '>', 3, 'bands with more than 3 members'),
        range=(['SessionID', 'BandID'], 'SessionDate', (2027, 2), 'Hours', '>=', 6, 'sessions in February 2027 that lasted 6 hours or more'),
        sub=(['BandName', 'Genre'], "Engineer = 'Mira'", 'bands that have recorded with the engineer Mira'),
        join=(['SessionDate', 'BandName', 'Hours'], "Engineer = 'Cai'", 'sessions engineered by Cai, together with the name of the band'),
        insert=('RECSESSION', (656, 'B23', '2027-03-20', 7, 'Mira'), 'Moorland (band B23) has booked a 7 hour session with Mira on 20 March 2027. The session ID is 656.'),
        update=('BAND', 'Members', 4, 'BandID', 'B23', 'Moorland (band B23) has taken on a new member and now has 4 members.'),
        all=('RECSESSION', "BandID = 'B21'", 'all sessions booked by band B21'),
        new=('EQUIPMENT', [('ItemNo', 'INT'), ('ItemName', 'VARCHAR(30)'), ('HireCharge', 'NUMERIC(5,2)'), ('NeedsRepair', 'BOOLEAN')], [(81, 'Valve amplifier', 25.00, 'FALSE'), (82, 'Condenser microphone', 12.50, 'TRUE')], 'ItemNo', 'The studio now hires out equipment and wants to store it in a table called EQUIPMENT.'),
    )))

C.append(dict(
    id='volunteer', intro='A wildlife charity stores details of its volunteers and the conservation tasks they sign up to in a relational database.',
    P=('VOLUNTEER', [('VolunteerID', 'INT'), ('VolunteerName', 'VARCHAR(30)'), ('Region', 'VARCHAR(15)'), ('YearsHelping', 'INT'), ('FirstAid', 'BOOLEAN')], 'VolunteerID',
       [(71, 'Rhian Morgan', 'North', 6, 'TRUE'), (72, 'Ola Adeyemi', 'South', 1, 'FALSE'), (73, 'Huw Parry', 'North', 3, 'FALSE'), (74, 'Mei Chen', 'West', 9, 'TRUE')]),
    K=('TASK', [('TaskID', 'CHAR(5)'), ('VolunteerID', 'INT'), ('TaskDate', 'DATE'), ('Activity', 'VARCHAR(25)'), ('Hours', 'INT')], 'TaskID', 'VolunteerID',
       [('T1101', 74, '2027-05-01', 'Hedge laying', 5), ('T1102', 71, '2027-05-08', 'Bird survey', 3), ('T1103', 73, '2027-05-22', 'Litter pick', 2), ('T1104', 72, '2027-06-05', 'Bird survey', 3), ('T1105', 74, '2027-06-12', 'Pond clearing', 6)]),
    money=None,
    asks=dict(
        order=(['VolunteerName', 'Region'], 'YearsHelping', True, 'volunteers'),
        text=(['VolunteerName', 'YearsHelping'], 'Region', 'North', 'volunteers in the North region'),
        num=('TASK', ['TaskID', 'Activity'], 'Hours', '>=', 5, 'tasks lasting 5 hours or more'),
        range=(['TaskID', 'VolunteerID'], 'TaskDate', (2027, 5), 'Hours', '<', 4, 'tasks in May 2027 lasting less than 4 hours'),
        sub=(['VolunteerName', 'Region'], "Activity = 'Bird survey'", 'volunteers who have signed up to a bird survey'),
        join=(['TaskDate', 'VolunteerName', 'Activity'], 'TASK.VolunteerID = 74', 'tasks done by volunteer 74, together with the volunteer\'s name'),
        insert=('TASK', ('T1106', 73, '2027-06-19', 'Hedge laying', 4), 'Huw Parry (volunteer 73) has signed up to 4 hours of hedge laying on 19 June 2027. The task ID is T1106.'),
        update=('VOLUNTEER', 'FirstAid', 'TRUE', 'VolunteerID', 73, 'Huw Parry (volunteer 73) has completed a first aid course.'),
        all=('TASK', 'VolunteerID = 74', 'all tasks done by volunteer 74'),
        new=('SITE', [('SiteCode', 'CHAR(4)'), ('SiteName', 'VARCHAR(30)'), ('AreaHectares', 'NUMERIC(6,2)'), ('PublicAccess', 'BOOLEAN')], [('S101', 'Afon Meadows', 12.50, 'TRUE'), ('S102', 'Cwm Wood', 40.75, 'FALSE')], 'SiteCode', 'The charity now wants to store details of the sites it manages in a table called SITE.'),
    )))

C.append(dict(
    id='dentist', intro='A dental practice keeps details of its patients and their appointments in a relational database.',
    P=('PATIENT', [('PatientNo', 'CHAR(6)'), ('Surname', 'VARCHAR(25)'), ('Forename', 'VARCHAR(20)'), ('DateOfBirth', 'DATE'), ('NHS', 'BOOLEAN')], 'PatientNo',
       [('P40021', 'Ward', 'Isla', '2009-04-17', 'TRUE'), ('P40022', 'Haddad', 'Omar', '1987-11-02', 'FALSE'), ('P40023', 'Griffiths', 'Seren', '2014-08-30', 'TRUE'), ('P40024', 'Clarke', 'Jacob', '1965-01-21', 'TRUE')]),
    K=('DENTALAPPT', [('ApptID', 'INT'), ('PatientNo', 'CHAR(6)'), ('ApptDate', 'DATE'), ('Treatment', 'VARCHAR(20)'), ('Charge', 'NUMERIC(6,2)')], 'ApptID', 'PatientNo',
       [(10301, 'P40022', '2027-09-03', 'Check-up', 55.00), (10302, 'P40024', '2027-09-03', 'Filling', 73.20), (10303, 'P40021', '2027-09-17', 'Check-up', 0.00), (10304, 'P40022', '2027-10-01', 'Crown', 420.00), (10305, 'P40023', '2027-10-08', 'Check-up', 0.00)]),
    money='Charge',
    asks=dict(
        order=(['Surname', 'Forename'], 'DateOfBirth', False, 'patients', 'order of DateOfBirth, oldest first'),
        text=(['Forename', 'Surname'], 'NHS', 'TRUE', 'NHS patients'),
        num=('DENTALAPPT', ['ApptID', 'PatientNo'], 'Charge', '>', 100, 'appointments with a charge of more than £100'),
        range=(['ApptID', 'Treatment'], 'ApptDate', (2027, 9), 'Charge', '>', 0, 'appointments in September 2027 that were charged for'),
        sub=(['Forename', 'Surname'], "Treatment = 'Check-up'", 'patients who have had a check-up'),
        join=(['ApptDate', 'Surname', 'Treatment'], "ApptDate = '03/09/2027'", 'appointments on 3 September 2027, together with the surname of the patient'),
        insert=('DENTALAPPT', (10306, 'P40024', '2027-10-15', 'Check-up', 27.40), 'Jacob Clarke (patient P40024) has a check-up on 15 October 2027 with a charge of £27.40. The appointment ID is 10306.'),
        update=('PATIENT', 'Surname', 'Haddad-Rees', 'PatientNo', 'P40022', 'Omar Haddad (patient P40022) has changed his surname to Haddad-Rees.'),
        all=('DENTALAPPT', "PatientNo = 'P40022'", 'all appointments for patient P40022'),
        new=('DENTIST', [('DentistID', 'CHAR(3)'), ('DentistName', 'VARCHAR(30)'), ('Surgery', 'INT'), ('TakesNHS', 'BOOLEAN')], [('D01', 'Dr Elin Rowlands', 1, 'TRUE'), ('D02', 'Dr Paul Singh', 2, 'FALSE')], 'DentistID', 'The practice now wants to store details of its dentists in a table called DENTIST.'),
    )))

C.append(dict(
    id='trips', intro='A secondary school stores details of its pupils and the payments made towards school trips in a relational database.',
    P=('TRIP', [('TripCode', 'CHAR(4)'), ('Destination', 'VARCHAR(30)'), ('DepartureDate', 'DATE'), ('TotalCost', 'NUMERIC(6,2)'), ('Places', 'INT')], 'TripCode',
       [('TR01', 'Snowdonia', '2027-06-14', 95.00, 40), ('TR02', 'Paris', '2027-07-05', 480.00, 30), ('TR03', 'Big Pit Museum', '2027-05-20', 18.00, 55), ('TR04', 'London Theatre', '2027-06-28', 140.00, 45)]),
    K=('PAYMENT', [('PaymentID', 'INT'), ('TripCode', 'CHAR(4)'), ('PupilName', 'VARCHAR(30)'), ('PaymentDate', 'DATE'), ('Amount', 'NUMERIC(6,2)')], 'PaymentID', 'TripCode',
       [(2201, 'TR02', 'Leo Barnes', '2027-01-08', 160.00), (2202, 'TR01', 'Maya Owen', '2027-01-15', 95.00), (2203, 'TR02', 'Zara Khan', '2027-02-05', 240.00), (2204, 'TR04', 'Leo Barnes', '2027-02-12', 70.00), (2205, 'TR03', 'Maya Owen', '2027-02-26', 18.00)]),
    money='Amount',
    asks=dict(
        order=(['Destination', 'TotalCost'], 'DepartureDate', False, 'trips', 'order of DepartureDate, earliest first'),
        text=(['PaymentID', 'Amount'], 'PupilName', 'Leo Barnes', 'payments made by Leo Barnes'),
        num=('TRIP', ['TripCode', 'Destination'], 'TotalCost', '>', 100, 'trips that cost more than £100'),
        range=(['PaymentID', 'PupilName'], 'PaymentDate', (2027, 2), 'Amount', '>=', 50, 'payments of £50 or more made in February 2027'),
        sub=(['Destination', 'DepartureDate'], "PupilName = 'Maya Owen'", 'trips that Maya Owen has paid towards'),
        join=(['PupilName', 'Destination', 'Amount'], 'Amount < 100', 'payments of less than £100, together with the destination of the trip'),
        insert=('PAYMENT', (2206, 'TR02', 'Leo Barnes', '2027-03-05', 160.00), 'Leo Barnes paid £160.00 towards the Paris trip (trip TR02) on 5 March 2027. The payment ID is 2206.'),
        update=('TRIP', 'Places', 35, 'TripCode', 'TR02', 'The Paris trip (trip TR02) now has 35 places available.'),
        all=('PAYMENT', "TripCode = 'TR02'", 'all payments made towards trip TR02'),
        new=('STAFFLEADER', [('StaffCode', 'CHAR(3)'), ('StaffName', 'VARCHAR(30)'), ('TripCode', 'CHAR(4)'), ('MinibusDriver', 'BOOLEAN')], [('HJL', 'Mrs H Lake', 'TR01', 'TRUE'), ('RBW', 'Mr R Bowen', 'TR02', 'FALSE')], 'StaffCode', 'The school now wants to store which staff lead each trip in a table called STAFFLEADER.'),
    )))

C.append(dict(
    id='plumbing', intro='A plumbing firm stores details of its engineers and the jobs they attend in a relational database.',
    P=('ENGINEER', [('EngineerID', 'CHAR(4)'), ('EngineerName', 'VARCHAR(30)'), ('BaseTown', 'VARCHAR(20)'), ('GasSafe', 'BOOLEAN'), ('HourlyRate', 'NUMERIC(5,2)')], 'EngineerID',
       [('E011', 'Rhodri Bell', 'Wrexham', 'TRUE', 48.00), ('E012', 'Kasia Zielinska', 'Mold', 'TRUE', 52.50), ('E013', 'Dean Shaw', 'Wrexham', 'FALSE', 40.00), ('E014', 'Priya Das', 'Chester', 'TRUE', 52.50)]),
    K=('JOB', [('JobRef', 'INT'), ('EngineerID', 'CHAR(4)'), ('JobDate', 'DATE'), ('JobType', 'VARCHAR(20)'), ('Hours', 'INT')], 'JobRef', 'EngineerID',
       [(30017, 'E012', '2027-11-01', 'Boiler service', 2), (30018, 'E013', '2027-11-01', 'Leak repair', 1), (30019, 'E011', '2027-11-15', 'Boiler install', 7), (30020, 'E014', '2027-11-29', 'Boiler service', 2), (30021, 'E013', '2027-12-06', 'Bathroom fit', 16)]),
    money='HourlyRate',
    asks=dict(
        order=(['EngineerName', 'HourlyRate'], 'EngineerName', False, 'engineers'),
        text=(['EngineerName', 'HourlyRate'], 'BaseTown', 'Wrexham', 'engineers based in Wrexham'),
        num=('JOB', ['JobRef', 'JobType'], 'Hours', '>', 5, 'jobs that took more than 5 hours'),
        range=(['JobRef', 'EngineerID'], 'JobDate', (2027, 11), 'Hours', '<=', 2, 'jobs in November 2027 that took 2 hours or less'),
        sub=(['EngineerName', 'BaseTown'], "JobType = 'Boiler service'", 'engineers who have carried out a boiler service'),
        join=(['JobDate', 'EngineerName', 'JobType'], "JobDate = '01/11/2027'", 'jobs on 1 November 2027, together with the name of the engineer'),
        insert=('JOB', (30022, 'E011', '2027-12-13', 'Leak repair', 1), 'Rhodri Bell (engineer E011) attended a 1 hour leak repair on 13 December 2027. The job reference is 30022.'),
        update=('ENGINEER', 'GasSafe', 'TRUE', 'EngineerID', 'E013', 'Dean Shaw (engineer E013) is now Gas Safe registered.'),
        all=('JOB', "EngineerID = 'E013'", 'all jobs attended by engineer E013'),
        new=('VAN', [('Registration', 'VARCHAR(8)'), ('EngineerID', 'CHAR(4)'), ('Mileage', 'INT'), ('Electric', 'BOOLEAN')], [('CN22 VHP', 'E011', 31200, 'FALSE'), ('CN25 XRA', 'E014', 8640, 'TRUE')], 'Registration', 'The firm now wants to store details of its vans in a table called VAN.'),
    )))

C.append(dict(
    id='venue', intro='A concert venue stores details of the acts it books and their gigs in a relational database.',
    P=('ACT', [('ActID', 'INT'), ('ActName', 'VARCHAR(30)'), ('HomeCountry', 'VARCHAR(20)'), ('Fee', 'NUMERIC(8,2)'), ('Headliner', 'BOOLEAN')], 'ActID',
       [(91, 'Copper Kites', 'Wales', 1500.00, 'FALSE'), (92, 'Lumen', 'Norway', 4200.00, 'TRUE'), (93, 'The Harbour Lights', 'Ireland', 2750.00, 'TRUE'), (94, 'Dusk Choir', 'Wales', 900.00, 'FALSE')]),
    K=('GIG', [('GigID', 'CHAR(5)'), ('ActID', 'INT'), ('GigDate', 'DATE'), ('TicketsSold', 'INT'), ('TicketPrice', 'NUMERIC(5,2)')], 'GigID', 'ActID',
       [('G2701', 92, '2027-03-12', 1180, 32.50), ('G2702', 91, '2027-03-19', 410, 15.00), ('G2703', 93, '2027-04-02', 960, 27.50), ('G2704', 94, '2027-04-09', 230, 12.00), ('G2705', 91, '2027-04-23', 655, 15.00)]),
    money='TicketPrice',
    asks=dict(
        order=(['ActName', 'Fee'], 'Fee', True, 'acts'),
        text=(['ActName', 'Fee'], 'HomeCountry', 'Wales', 'acts from Wales'),
        num=('GIG', ['GigID', 'GigDate'], 'TicketsSold', '>', 900, 'gigs that sold more than 900 tickets'),
        range=(['GigID', 'ActID'], 'GigDate', (2027, 4), 'TicketsSold', '>=', 500, 'gigs in April 2027 that sold 500 tickets or more'),
        sub=(['ActName', 'HomeCountry'], 'TicketPrice < 20', 'acts that have played a gig with tickets under £20'),
        join=(['GigDate', 'ActName', 'TicketsSold'], 'Headliner = TRUE', 'gigs by headline acts, together with the name of the act'),
        insert=('GIG', ('G2706', 93, '2027-05-07', 1020, 27.50), 'The Harbour Lights (act 93) played on 7 May 2027, selling 1020 tickets at £27.50 each. The gig ID is G2706.'),
        update=('ACT', 'Fee', 1800.00, 'ActID', 91, 'The fee for Copper Kites (act 91) has risen to £1800.00.'),
        all=('GIG', 'ActID = 91', 'all gigs played by act 91'),
        new=('STEWARD', [('StewardID', 'CHAR(4)'), ('StewardName', 'VARCHAR(30)'), ('ShiftRate', 'NUMERIC(5,2)'), ('Licensed', 'BOOLEAN')], [('ST01', 'Gareth Hopkins', 72.00, 'TRUE'), ('ST02', 'Abi Mensah', 64.00, 'FALSE')], 'StewardID', 'The venue now wants to store details of its stewards in a table called STEWARD.'),
    )))

C.append(dict(
    id='ski', intro='A dry ski slope stores details of its instructors and the group sessions they teach in a relational database.',
    P=('INSTRUCTOR', [('InstructorID', 'CHAR(3)'), ('InstructorName', 'VARCHAR(30)'), ('Discipline', 'VARCHAR(12)'), ('Level', 'INT'), ('StartYear', 'INT')], 'InstructorID',
       [('I01', 'Carys Lloyd', 'Ski', 3, 2015), ('I02', 'Ben Hart', 'Snowboard', 2, 2021), ('I03', 'Noor Saleh', 'Ski', 4, 2011), ('I04', 'Liam Pugh', 'Snowboard', 1, 2025)]),
    K=('GROUPSESSION', [('SessionNo', 'INT'), ('InstructorID', 'CHAR(3)'), ('SessionDate', 'DATE'), ('GroupSize', 'INT'), ('PricePerPerson', 'NUMERIC(5,2)')], 'SessionNo', 'InstructorID',
       [(501, 'I03', '2027-12-04', 8, 22.00), (502, 'I02', '2027-12-04', 5, 25.00), (503, 'I01', '2027-12-18', 10, 22.00), (504, 'I04', '2028-01-08', 4, 25.00), (505, 'I03', '2028-01-15', 6, 30.00)]),
    money='PricePerPerson',
    asks=dict(
        order=(['InstructorName', 'Discipline'], 'StartYear', False, 'instructors', 'order of StartYear, longest serving first'),
        text=(['InstructorName', 'Level'], 'Discipline', 'Snowboard', 'snowboard instructors'),
        num=('GROUPSESSION', ['SessionNo', 'SessionDate'], 'GroupSize', '>=', 8, 'sessions with a group of 8 or more'),
        range=(['SessionNo', 'InstructorID'], 'SessionDate', (2027, 12), 'PricePerPerson', '=', 22, 'sessions in December 2027 priced at £22.00 per person'),
        sub=(['InstructorName', 'Level'], 'GroupSize < 6', 'instructors who have taught a group of fewer than 6'),
        join=(['SessionDate', 'InstructorName', 'GroupSize'], "Discipline = 'Ski'", 'ski sessions, together with the name of the instructor'),
        insert=('GROUPSESSION', (506, 'I01', '2028-01-22', 9, 22.00), 'Carys Lloyd (instructor I01) will teach a group of 9 on 22 January 2028 at £22.00 per person. The session number is 506.'),
        update=('INSTRUCTOR', 'Level', 2, 'InstructorID', 'I04', 'Liam Pugh (instructor I04) has qualified at level 2.'),
        all=('GROUPSESSION', "InstructorID = 'I03'", 'all sessions taught by instructor I03'),
        new=('SKIHIRE', [('ItemCode', 'CHAR(5)'), ('ItemType', 'VARCHAR(12)'), ('LengthCm', 'INT'), ('Waxed', 'BOOLEAN')], [('SK140', 'Skis', 140, 'TRUE'), ('SB152', 'Snowboard', 152, 'FALSE')], 'ItemCode', 'The slope now wants to store the equipment it hires out in a table called SKIHIRE.'),
    )))
