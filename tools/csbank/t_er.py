"""ER diagrams and third normal form designs, twins of Oct 2021 Q2, 2019 Q10, 2023 Q3(b), SAM Q10 (a paragraph of
plain sentences) and Oct 2020 Q2 (one flat table with a repeating group). See docs/cs-c2-replication.md section 2.
Every scenario has exactly the one-to-many links its sentences state, and its design is written from the same data,
so the ER marks and the table marks always agree."""
from core import svg_tables

TOPIC = 'Databases and SQL'

# (id, paragraph, {TABLE: (primary key, [other fields], [foreign keys])}, [(one, many, reading)])
S = [
 ('tutor', 'A tutoring agency wants a database to record its sessions. Each tutor can teach many sessions, but each session is taught by one tutor. A student can book many sessions, and each session is for one student only. Sessions take place in rooms at the agency\'s centre; a room is used for many sessions over a week.',
  {'TUTOR': ('TutorID', ['TutorName', 'Subject'], []), 'STUDENT': ('StudentID', ['StudentName', 'Phone'], []), 'ROOM': ('RoomNo', ['Capacity'], []), 'SESSION': ('SessionID', ['SessionDate', 'StartTime'], ['TutorID', 'StudentID', 'RoomNo'])},
  [('TUTOR', 'SESSION', 'one tutor teaches many sessions'), ('STUDENT', 'SESSION', 'one student books many sessions'), ('ROOM', 'SESSION', 'one room is used for many sessions')]),
 ('carshare', 'A car club keeps its cars at several car parks around a city. Each car park holds many cars, but a car is always kept at one car park. Members book cars by the hour. A member can make many bookings; each booking is made by one member and is for one car.',
  {'CARPARK': ('CarParkID', ['Address', 'Spaces'], []), 'CAR': ('CarID', ['Registration', 'Model'], ['CarParkID']), 'MEMBER': ('MemberID', ['MemberName', 'LicenceNo'], []), 'BOOKING': ('BookingID', ['StartTime', 'Hours'], ['MemberID', 'CarID'])},
  [('CARPARK', 'CAR', 'one car park holds many cars'), ('CAR', 'BOOKING', 'one car has many bookings'), ('MEMBER', 'BOOKING', 'one member makes many bookings')]),
 ('allotment', 'An allotment society manages plots on several sites. Each site is divided into many plots. A plot holder may rent more than one plot, but each plot is rented by only one plot holder. Plot holders pay their rent in instalments, so one plot holder makes many payments.',
  {'SITE': ('SiteID', ['SiteName', 'Town'], []), 'PLOT': ('PlotID', ['SizeM2', 'AnnualRent'], ['SiteID', 'HolderID']), 'HOLDER': ('HolderID', ['HolderName', 'Email'], []), 'PAYMENT': ('PaymentID', ['PaymentDate', 'Amount'], ['HolderID'])},
  [('SITE', 'PLOT', 'one site has many plots'), ('HOLDER', 'PLOT', 'one plot holder rents many plots'), ('HOLDER', 'PAYMENT', 'one plot holder makes many payments')]),
 ('escape', 'An escape room company has several branches, and each branch has many rooms. Customers book games. A customer can make many bookings, and each booking is for one game in one room at a set time.',
  {'BRANCH': ('BranchID', ['Town', 'Phone'], []), 'ROOM': ('RoomID', ['Theme', 'MaxPlayers'], ['BranchID']), 'CUSTOMER': ('CustomerID', ['CustomerName', 'Email'], []), 'GAMEBOOKING': ('BookingID', ['GameDate', 'StartTime', 'Players'], ['RoomID', 'CustomerID'])},
  [('BRANCH', 'ROOM', 'one branch has many rooms'), ('ROOM', 'GAMEBOOKING', 'one room has many bookings'), ('CUSTOMER', 'GAMEBOOKING', 'one customer makes many bookings')]),
 ('photo', 'A photography competition has several categories. Entrants submit photographs: an entrant may submit many entries, but each entry is in one category only. Each category receives many entries. Every entry is scored by one judge, and each judge scores many entries.',
  {'CATEGORY': ('CategoryID', ['CategoryName'], []), 'ENTRANT': ('EntrantID', ['EntrantName', 'Email'], []), 'JUDGE': ('JudgeID', ['JudgeName'], []), 'ENTRY': ('EntryID', ['Title', 'Score'], ['CategoryID', 'EntrantID', 'JudgeID'])},
  [('CATEGORY', 'ENTRY', 'one category receives many entries'), ('ENTRANT', 'ENTRY', 'one entrant submits many entries'), ('JUDGE', 'ENTRY', 'one judge scores many entries')]),
 ('ward', 'A hospital wants to record the patients on its wards. Each ward holds many patients, and a patient is on one ward at a time. Each patient is under the care of one consultant, who may look after many patients. Nurses record observations of each patient several times a day.',
  {'WARD': ('WardID', ['WardName', 'Beds'], []), 'CONSULTANT': ('ConsultantID', ['ConsultantName', 'Speciality'], []), 'PATIENT': ('PatientID', ['PatientName', 'DateOfBirth'], ['WardID', 'ConsultantID']), 'OBSERVATION': ('ObsID', ['ObsTime', 'Temperature', 'HeartRate'], ['PatientID'])},
  [('WARD', 'PATIENT', 'one ward holds many patients'), ('CONSULTANT', 'PATIENT', 'one consultant cares for many patients'), ('PATIENT', 'OBSERVATION', 'one patient has many observations; a NURSE table linked to OBSERVATION is also accepted')]),
 ('devices', 'A school lends laptops and cameras to its students. Each device belongs to one department, and a department owns many devices. A student can borrow devices many times; each loan is of one device to one student.',
  {'DEPARTMENT': ('DeptID', ['DeptName'], []), 'DEVICE': ('DeviceID', ['DeviceType', 'SerialNo'], ['DeptID']), 'STUDENT': ('StudentID', ['StudentName', 'TutorGroup'], []), 'LOAN': ('LoanID', ['DateOut', 'DateDue'], ['DeviceID', 'StudentID'])},
  [('DEPARTMENT', 'DEVICE', 'one department owns many devices'), ('DEVICE', 'LOAN', 'one device has many loans'), ('STUDENT', 'LOAN', 'one student makes many loans')]),
 ('festival', 'A music festival has several stages. Each stage hosts many performances, and each performance takes place on one stage. An artist may give more than one performance during the festival. Every artist is represented by one manager, but a manager may represent many artists.',
  {'STAGE': ('StageID', ['StageName'], []), 'MANAGER': ('ManagerID', ['ManagerName', 'Phone'], []), 'ARTIST': ('ArtistID', ['ArtistName', 'Genre'], ['ManagerID']), 'PERFORMANCE': ('PerformanceID', ['Day', 'StartTime'], ['StageID', 'ArtistID'])},
  [('STAGE', 'PERFORMANCE', 'one stage hosts many performances'), ('ARTIST', 'PERFORMANCE', 'one artist gives many performances'), ('MANAGER', 'ARTIST', 'one manager represents many artists')]),
 ('taxi', 'A taxi firm records every journey it makes. Each journey is made by one driver in one of the firm\'s vehicles. A driver makes many journeys, and each vehicle is used for many journeys. Account customers book journeys; a customer may book many journeys.',
  {'DRIVER': ('DriverID', ['DriverName', 'BadgeNo'], []), 'VEHICLE': ('VehicleID', ['Registration', 'Seats'], []), 'CUSTOMER': ('CustomerID', ['CompanyName', 'Phone'], []), 'JOURNEY': ('JourneyID', ['PickUpTime', 'Fare'], ['DriverID', 'VehicleID', 'CustomerID'])},
  [('DRIVER', 'JOURNEY', 'one driver makes many journeys'), ('VEHICLE', 'JOURNEY', 'one vehicle is used for many journeys'), ('CUSTOMER', 'JOURNEY', 'one customer books many journeys')]),
 ('campsite', 'A campsite is split into fields, and each field contains many pitches. Guests book stays: each stay is on one pitch, and a pitch has many stays over a season. A guest may return and book many stays.',
  {'FIELD': ('FieldID', ['FieldName', 'HasHookUp'], []), 'PITCH': ('PitchID', ['PitchSize'], ['FieldID']), 'GUEST': ('GuestID', ['GuestName', 'Postcode'], []), 'STAY': ('StayID', ['ArrivalDate', 'Nights'], ['PitchID', 'GuestID'])},
  [('FIELD', 'PITCH', 'one field contains many pitches'), ('PITCH', 'STAY', 'one pitch has many stays'), ('GUEST', 'STAY', 'one guest books many stays')]),
 ('exams', 'An exam centre enters candidates for examination papers. Each candidate is registered at one centre, and a centre has many candidates. A candidate can be entered for many papers, and many candidates sit each paper, so each entry records one candidate sitting one paper.',
  {'CENTRE': ('CentreNo', ['CentreName'], []), 'CANDIDATE': ('CandidateNo', ['CandidateName', 'DateOfBirth'], ['CentreNo']), 'PAPER': ('PaperCode', ['PaperTitle', 'ExamDate'], []), 'ENTRY': ('EntryID', ['Mark'], ['CandidateNo', 'PaperCode'])},
  [('CENTRE', 'CANDIDATE', 'one centre has many candidates'), ('CANDIDATE', 'ENTRY', 'one candidate has many entries'), ('PAPER', 'ENTRY', 'one paper has many entries')]),
 ('craft', 'A craft centre runs workshops. Each workshop is led by one tutor, and a tutor can lead many workshops. People book places on workshops: an attendee may book places on many workshops, and each workshop has many places booked.',
  {'TUTOR': ('TutorID', ['TutorName', 'Craft'], []), 'WORKSHOP': ('WorkshopID', ['WorkshopDate', 'Price'], ['TutorID']), 'ATTENDEE': ('AttendeeID', ['AttendeeName', 'Email'], []), 'PLACE': ('PlaceID', ['DateBooked'], ['WorkshopID', 'AttendeeID'])},
  [('TUTOR', 'WORKSHOP', 'one tutor leads many workshops'), ('WORKSHOP', 'PLACE', 'one workshop has many places booked'), ('ATTENDEE', 'PLACE', 'one attendee books many places')]),
 ('mot', 'A vehicle testing centre records MOT tests. Each test is carried out on one vehicle by one tester. A vehicle is tested many times over its life, and a tester carries out many tests. Each vehicle has one registered owner, though an owner may have several vehicles.',
  {'OWNER': ('OwnerID', ['OwnerName', 'Address'], []), 'VEHICLE': ('Registration', ['Make', 'Model'], ['OwnerID']), 'TESTER': ('TesterID', ['TesterName'], []), 'MOTTEST': ('TestID', ['TestDate', 'Result'], ['Registration', 'TesterID'])},
  [('OWNER', 'VEHICLE', 'one owner has many vehicles'), ('VEHICLE', 'MOTTEST', 'one vehicle has many tests'), ('TESTER', 'MOTTEST', 'one tester carries out many tests')]),
 ('charity', 'A charity runs several shops, each of which sells many donated items. Each item is sold in one shop. A donor may give many items, but each item comes from a single donor. Each item is priced by one volunteer, and a volunteer prices many items.',
  {'SHOP': ('ShopID', ['Town'], []), 'DONOR': ('DonorID', ['DonorName', 'GiftAid'], []), 'VOLUNTEER': ('VolunteerID', ['VolunteerName'], []), 'ITEM': ('ItemID', ['Description', 'Price'], ['ShopID', 'DonorID', 'VolunteerID'])},
  [('SHOP', 'ITEM', 'one shop sells many items'), ('DONOR', 'ITEM', 'one donor gives many items'), ('VOLUNTEER', 'ITEM', 'one volunteer prices many items')]),
 ('swim', 'A swimming club runs classes for children. Each child is registered by one parent, and a parent may register several children. A child can be enrolled in many classes each term, and each class has many children enrolled.',
  {'PARENT': ('ParentID', ['ParentName', 'Phone'], []), 'CHILD': ('ChildID', ['ChildName', 'DateOfBirth'], ['ParentID']), 'CLASS': ('ClassID', ['Day', 'StartTime', 'Level'], []), 'ENROLMENT': ('EnrolmentID', ['Term'], ['ChildID', 'ClassID'])},
  [('PARENT', 'CHILD', 'one parent registers many children'), ('CHILD', 'ENROLMENT', 'one child has many enrolments'), ('CLASS', 'ENROLMENT', 'one class has many enrolments')]),
 ('takeaway', 'A takeaway restaurant takes orders online. A customer can place many orders. Each order can contain many different dishes, and each dish can appear on many orders, so the quantity of each dish on an order must also be stored.',
  {'CUSTOMER': ('CustomerID', ['CustomerName', 'Address'], []), 'CUSTORDER': ('OrderID', ['OrderTime'], ['CustomerID']), 'DISH': ('DishID', ['DishName', 'Price'], []), 'ORDERLINE': ('OrderLineID', ['Quantity'], ['OrderID', 'DishID'])},
  [('CUSTOMER', 'CUSTORDER', 'one customer places many orders'), ('CUSTORDER', 'ORDERLINE', 'one order has many order lines'), ('DISH', 'ORDERLINE', 'one dish appears on many order lines')]),
]

ADV3NF = [['1', 'names an advantage: no data is duplicated, or data integrity is kept'],
          ['1', 'expands it: each fact is stored once, so the file is smaller and a change is made in one place only, with no out of date copies']]

def er_rows(rels):
    return [['1', '%s to %s one-to-many (%s)' % (a, b, w)] for a, b, w in rels] + [['', 'Draw each link with a crow\'s foot at the many end. A many-to-many link scores nothing.']]

def design(tabs):
    out = []
    for t, (pk, fields, fks) in tabs.items():
        out.append('%s (%s [P]%s%s)' % (t, pk, ''.join(', ' + f for f in fields), ''.join(', %s [F]' % f for f in fks)))
    return out

def design_rows(tabs, marks):
    fkrows = [['1', '%s [F] in %s' % (f, t)] for t, (pk, fl, fks) in tabs.items() for f in fks]
    pk = ['1', 'a primary key in every table: ' + ', '.join('%s [P]' % v[0] for v in tabs.values())]
    rows = []
    if marks == 5: rows = [['1', 'four tables: ' + ', '.join(tabs)], pk]
    elif marks == 6: rows = [['1', 'four named tables: ' + ', '.join(tabs)], ['1', 'primary keys in two tables'], ['1', 'primary keys in all four tables']]
    else: rows = [pk]
    need = marks - len(rows)
    if len(fkrows) <= need: rows += fkrows
    else:
        rows.append(['', 'One mark for each foreign key, up to a maximum of %d marks.' % need])
        rows += fkrows[:need] + [['ALT 1', r[1]] for r in fkrows[need:]]
    if marks - sum(int(r[0]) for r in rows if r[0].isdigit()) > 0:
        rows.append(['1', 'fields placed in the right tables, with no repeated data'])
    rows.append(['', 'Model design: ' + '; '.join(design(tabs)) + '. Ignore additional fields.'])
    return rows

SHAPES = [
    ('2021 C2 Q2', lambda tabs, rels: [('a', 'Produce an entity relationship diagram for this scenario.', er_rows(rels)),
                                        ('b', 'Design a database structure in third normal form for the %s system, clearly showing the primary key [P] and foreign keys [F] in each table.' , design_rows(tabs, 4)),
                                        ('c', 'Describe one advantage of storing this data in third normal form.', ADV3NF)], 1780),
    ('2019 C2 Q10', lambda tabs, rels: [('a', 'Draw an entity-relationship diagram in third-normal form to illustrate the scenario described above.', er_rows(rels)),
                                         ('b', 'Produce a design for the database, clearly indicating the fields which link the tables.', design_rows(tabs, 5))], 1800),
    ('2023 C2 Q3', lambda tabs, rels: [('i', 'Produce an entity relationship diagram for this scenario.', er_rows(rels)),
                                        ('ii', 'Design a database structure in third normal form for the %s system.', design_rows(tabs, 4))], 1780),
    ('SAM C2 Q10', lambda tabs, rels: [('a', 'Draw an entity relationship diagram to represent this data.', er_rows(rels)),
                                        ('b', 'Using standard notation, show the tables needed for a relational database in third normal form, identifying all primary and foreign keys.', design_rows(tabs, 6))], 1820),
]

NAMES = dict(tutor='tutoring', carshare='car club', allotment='allotment', escape='booking', photo='competition', ward='ward', devices='loans', festival='festival', taxi='journey',
             campsite='booking', exams='entries', craft='workshop', mot='testing', charity='shop', swim='class', takeaway='ordering')

# Oct 2020 Q2 twins: one flat table with a repeating group
FLAT = [
 ('coach', 'A coach company records its bookings in a single table. A customer can make many bookings and can choose which seats they want. Each tour runs on many departure dates.',
  ['BookingID', 'Tour', 'Departure', 'Seats', 'CustomerName'], [['B5501', 'Highlands', '04/06/2027', '14, 15', 'A Jenkins'], ['B5502', 'Lake District', '11/06/2027', '3', 'R Osei'], ['B5503', 'Highlands', '04/06/2027', '22, 23, 24', 'A Jenkins']],
  {'TOUR': ('TourID', ['TourName'], []), 'DEPARTURE': ('DepartureID', ['DepartureDate'], ['TourID']), 'CUSTOMER': ('CustomerID', ['CustomerName'], []), 'BOOKING': ('BookingID', [], ['CustomerID']), 'SEAT': ('SeatID', ['SeatNo'], ['DepartureID', 'BookingID'])},
  [('TOUR', 'DEPARTURE', 'one tour has many departures'), ('DEPARTURE', 'SEAT', 'one departure has many seats booked'), ('BOOKING', 'SEAT', 'one booking is for many seats'), ('CUSTOMER', 'BOOKING', 'one customer makes many bookings')]),
 ('sports', 'A sports centre stores its court bookings in a single table. A club can make many bookings and can book more than one court at a time. Each activity runs in many sessions.',
  ['BookingRef', 'Activity', 'Session', 'Courts', 'ClubName'], [['C301', 'Badminton', 'Mon 18:00', '1, 2', 'Shuttle Stars'], ['C302', 'Netball', 'Tue 19:00', '4', 'Valley Netball'], ['C303', 'Badminton', 'Mon 18:00', '3', 'Smash Club']],
  {'ACTIVITY': ('ActivityID', ['ActivityName'], []), 'SESSION': ('SessionID', ['DayTime'], ['ActivityID']), 'CLUB': ('ClubID', ['ClubName'], []), 'BOOKING': ('BookingRef', [], ['ClubID']), 'COURTBOOKED': ('CourtBookedID', ['CourtNo'], ['SessionID', 'BookingRef'])},
  [('ACTIVITY', 'SESSION', 'one activity runs in many sessions'), ('SESSION', 'COURTBOOKED', 'one session has many courts booked'), ('BOOKING', 'COURTBOOKED', 'one booking is for many courts'), ('CLUB', 'BOOKING', 'one club makes many bookings')]),
 ('dinner', 'A hotel restaurant records table bookings for its special events in a single table. A guest can make many bookings and may book several tables. Each event has more than one sitting.',
  ['BookingNo', 'Event', 'Sitting', 'Tables', 'GuestName'], [['801', 'Burns Night', '19:00', 'T4, T5', 'M Rees'], ['802', 'Wine Tasting', '18:30', 'T2', 'K Shah'], ['803', 'Burns Night', '21:00', 'T1, T7', 'M Rees']],
  {'EVENT': ('EventID', ['EventName'], []), 'SITTING': ('SittingID', ['StartTime'], ['EventID']), 'GUEST': ('GuestID', ['GuestName'], []), 'BOOKING': ('BookingNo', [], ['GuestID']), 'TABLEBOOKED': ('TableBookedID', ['TableNo'], ['SittingID', 'BookingNo'])},
  [('EVENT', 'SITTING', 'one event has many sittings'), ('SITTING', 'TABLEBOOKED', 'one sitting has many tables booked'), ('BOOKING', 'TABLEBOOKED', 'one booking is for many tables'), ('GUEST', 'BOOKING', 'one guest makes many bookings')]),
 ('lockers', 'A swimming pool records locker rentals in a single table. A member can make many rentals and may rent several lockers at once. Each changing area has many rental periods.',
  ['RentalID', 'Area', 'Period', 'Lockers', 'MemberName'], [['R71', 'Poolside', 'Autumn', '12, 13', 'J Ellis'], ['R72', 'Gym', 'Autumn', '40', 'T Ahmed'], ['R73', 'Poolside', 'Spring', '12', 'J Ellis']],
  {'AREA': ('AreaID', ['AreaName'], []), 'PERIOD': ('PeriodID', ['PeriodName'], ['AreaID']), 'MEMBER': ('MemberID', ['MemberName'], []), 'RENTAL': ('RentalID', [], ['MemberID']), 'LOCKERRENTED': ('LockerRentedID', ['LockerNo'], ['PeriodID', 'RentalID'])},
  [('AREA', 'PERIOD', 'one area has many rental periods'), ('PERIOD', 'LOCKERRENTED', 'one period has many lockers rented'), ('RENTAL', 'LOCKERRENTED', 'one rental is for many lockers'), ('MEMBER', 'RENTAL', 'one member makes many rentals')]),
]

def register(B):
    for i, (sid, para, tabs, rels) in enumerate(S):
        for k in ([i % 4] + ([(i + 1) % 4] if i % 3 == 0 else [])):
            src, mk, r = SHAPES[k]
            parts = [(lab, q.replace('%s', NAMES[sid]) if '%s' in q else q, rows) for lab, q, rows in mk(tabs, rels)]
            B.add(TOPIC, 'ER diagrams and normalisation', para, parts=parts, source=src, style='exam', rating=r, tpl='er_' + src.replace(' ', '_'),
                  explanation='Read every sentence for a one-to-many link: "each X ... many Y" puts X\'s key in Y as a foreign key. A many-to-many (many children in many classes) needs a link table between them. Model design: ' + '; '.join(design(tabs)) + '.')
        B.add(TOPIC, 'ER diagrams and normalisation', para + '\nProduce an entity relationship diagram for this scenario.', scheme=er_rows(rels), style='skill', rating=1680, tpl='er_skill_er',
              explanation='Model: ' + '; '.join('%s one-to-many %s' % (a, b) for a, b, w in rels) + '.')
        B.add(TOPIC, 'ER diagrams and normalisation', para + '\nDesign a database structure in third normal form for this scenario. Show the primary key [P] and any foreign keys [F] in each table.', scheme=design_rows(tabs, 4), style='skill', rating=1720, tpl='er_skill_3nf',
              explanation='One table per entity. The table on the many side of each link holds the foreign key.')
    for i, (fid, para, head, rows, tabs, rels) in enumerate(FLAT):
        fig = svg_tables([('', head, rows)])
        q = para + ' Part of the table is shown in Figure 1.'
        B.add(TOPIC, 'ER diagrams and normalisation', q, parts=[
            ('a', 'Draw an entity relationship diagram in third normal form for this data.', er_rows(rels)),
            ('b', 'Show the structure of the tables needed, with all primary and foreign keys.', [['', 'One mark for primary keys in two tables, two marks for all five (a compound key is accepted).'], ['1', 'primary keys in two tables'], ['1', 'primary keys in all five tables: ' + ', '.join('%s [P]' % v[0] for v in tabs.values())]] + [['1', '%s [F] in %s' % (f, t)] for t, (pk, fl, fks) in tabs.items() for f in fks][:2] + [['ALT 1', '%s [F] in %s' % (f, t)] for t, (pk, fl, fks) in tabs.items() for f in fks][2:] + [['', 'Model design: ' + '; '.join(design(tabs)) + '.']]),
        ], source='2020 C2 Q2', style='exam', rating=1820, tpl='er_flat', diagram=fig,
              explanation='The %s column holds more than one value, so the data is not even in first normal form. Split the repeating group into its own table, with one row for each value, linked to the booking and to the %s.' % (head[3], head[2].lower()))
        B.add(TOPIC, 'ER diagrams and normalisation', q + '\nExplain why this table is not in first normal form.', scheme=[['1', 'the %s field holds more than one value in a record (it is not atomic)' % head[3]], ['1', 'this is a repeating group, so each value should be stored in its own row in a separate table']],
              style='skill', rating=1640, tpl='er_flat_1nf', diagram=fig, explanation='First normal form needs atomic values and no repeating groups.')
