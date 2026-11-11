"""Model answers for the ER/EER drawing questions of chapters 3 and 4.

DRAWINGS maps a unique piece of the question text to (svg, notes_html).
These are not official answers: they are one correct design drawn from the requirements
with the slide notation; other correct designs exist.
"""
from erdraw import ER


def university_m26():
    d = ER(1240, 720)
    d.E("T", 190, 320, "TEACHER")
    d.A("T", 80, 220, "TeacherCode", "key")
    d.A("T", 210, 200, "Rank")
    d.A("T", 330, 220, "Department")
    d.A("T", 70, 330, "Address")
    n = d.A("T", 190, 450, "Name")
    d.A(n, 70, 540, "FirstName")
    d.A(n, 190, 570, "MiddleName")
    d.A(n, 320, 540, "FamilyName")
    d.R("TE", 420, 320, "TEACHES")
    d.E("C", 640, 320, "COURSE")
    d.A("C", 540, 200, "CourseNo", "key")
    d.A("C", 660, 175, "CourseName")
    d.A("C", 780, 210, "CreditHours")
    d.R("RG", 860, 320, "REGISTERS")
    d.E("S", 1080, 320, "STUDENT")
    d.A("S", 980, 200, "StudentNo", "key")
    d.A("S", 1100, 180, "Name")
    d.A("S", 1180, 240, "Major")
    d.A("S", 1170, 420, "DateOfBirth")
    d.A("S", 1040, 450, "Email", "multi")
    d.R("H", 640, 480, "HAS")
    d.E("SE", 640, 630, "SECTION")
    d.A("SE", 500, 670, "SectionNo", "key")
    d.A("SE", 780, 670, "Location")
    d.L("T", "TE", "(1,4)", total=True); d.L("C", "TE", "(1,2)", total=True)
    d.L("C", "RG", "(0,N)"); d.L("S", "RG", "(0,N)")
    d.L("C", "H", "(1,N)", total=True); d.L("SE", "H", "(1,1)", total=True)
    return d.svg("University ER diagram"), (
        "<ul><li><b>TEACHES</b> is M:N: a teacher teaches at most 4 courses <b>(1,4)</b>, a course is taught by at most 2 teachers <b>(1,2)</b>. The minimum of 1 is an assumption; the question only fixes the maximums, so (0,4) and (0,2) are also acceptable.</li>"
        "<li><b>REGISTERS</b> is M:N with <b>(0,N)</b> on both sides.</li>"
        "<li><b>HAS</b> is 1:N: a course has one or more sections, each section belongs to exactly one course <b>(1,1)</b>.</li>"
        "<li><b>Name</b> of TEACHER is composite; <b>Email</b> of STUDENT is multivalued (double oval).</li>"
        "<li>SECTION is a strong entity because the requirement says its number is unique. If section numbers repeat per course, make SECTION weak with a partial key and HAS identifying.</li></ul>")


def bookstore():
    d = ER(1000, 650)
    d.E("BS", 150, 130, "BOOKSTORE")
    d.A("BS", 70, 45, "ID", "key")
    d.A("BS", 220, 45, "Name")
    d.R("H", 150, 300, "HAS", ident=True)
    d.E("BR", 150, 470, "BRANCH", weak=True)
    d.A("BR", 80, 580, "BranchNo", "partial")
    d.A("BR", 240, 580, "Location")
    d.R("OF", 400, 470, "OFFERS")
    d.E("B", 650, 470, "BOOK")
    d.A("B", 560, 590, "ISBN", "key")
    d.A("B", 680, 600, "Title")
    d.A("B", 800, 570, "Price")
    d.E("CU", 650, 140, "CUSTOMER")
    d.A("CU", 520, 60, "ID", "key")
    d.A("CU", 660, 45, "Name")
    ad = d.A("CU", 810, 110, "Address")
    d.A(ad, 920, 50, "City")
    d.A(ad, 920, 170, "Street")
    d.R("BU", 560, 305, "BUYS")
    d.R("BO", 770, 305, "BORROWS")
    d.A("BO", 910, 305, "BorrowDate")
    d.L("BS", "H", "1"); d.L("BR", "H", "N", total=True)
    d.L("BR", "OF", "M"); d.L("B", "OF", "N", total=True)
    d.L("CU", "BU", "M", total=True); d.L("B", "BU", "N")
    d.L("CU", "BO", "N"); d.L("B", "BO", "1")
    return d.svg("Bookstore ER diagram"), (
        "<ul><li><b>BRANCH</b> is a weak entity (double rectangle): its branch number is unique only within its bookstore, so its key is (Bookstore ID, BranchNo). <b>HAS</b> is the identifying relationship (double diamond), 1:N, with total participation of BRANCH (double line).</li>"
        "<li><b>OFFERS</b> is M:N; BOOK participates totally because every book is offered by at least one branch.</li>"
        "<li><b>BUYS</b> is M:N; CUSTOMER participates totally because every customer buys at least one book.</li>"
        "<li><b>BORROWS</b> is N:1: a customer borrows one book at a time; the borrowing date is an attribute of the relationship.</li>"
        "<li><b>Address</b> is composite (City, Street).</li></ul>")


def restaurant():
    # follows the official model answer printed in Mid-CS370-3rd-2023-MA.pdf
    d = ER(900, 900)
    d.E("EM", 480, 110, "EMPLOYEE")
    d.A("EM", 410, 30, "ID", "key")
    d.A("EM", 560, 30, "Name")
    d.E("CA", 220, 310, "CASHIER")
    d.E("WA", 480, 310, "WAITER")
    d.E("CH", 740, 310, "CHEF")
    d.SPEC("EM", 480, 205, "d", ["CA", "WA", "CH"], total=True)
    d.R("PT", 220, 430, "PAID_TO")
    d.R("TA", 480, 430, "TAKE")
    d.R("PR", 740, 430, "PREPARE")
    d.E("BI", 220, 560, "BILL")
    d.A("BI", 70, 510, "BNo", "key")
    d.A("BI", 70, 600, "Details")
    d.E("O", 480, 560, "ORDER")
    d.A("O", 650, 590, "ONo", "key")
    d.A("O", 760, 560, "Items")
    d.A("O", 740, 640, "Price")
    d.R("PY", 220, 690, "PAY")
    d.R("PL", 480, 690, "PLACE")
    d.E("CU", 480, 820, "CUSTOMER")
    d.A("CU", 660, 760, "CID", "key")
    d.A("CU", 720, 820, "Contact")
    d.A("CU", 660, 880, "CName")
    d.L("CA", "PT", "N"); d.L("BI", "PT", "M", total=True)
    d.L("WA", "TA", "N"); d.L("O", "TA", "M", total=True)
    d.L("CH", "PR", "N"); d.L("O", "PR", "M", total=True)
    d.L("BI", "PY", "N", total=True); d.L("CU", "PY", "1")
    d.L("O", "PL", "N", total=True); d.L("CU", "PL", "1")
    return d.svg("Restaurant EER diagram"), (
        "<p>Redrawn from the official model answer in the exam file. Marking scheme: 7 entities (0.25 each), 5 relationships (0.25 each), attributes 1, specialization 1, cardinality 1, participation (total/partial) 1; minus 0.25 for each mistake.</p>"
        "<ul><li><b>7 entities:</b> EMPLOYEE, CASHIER, WAITER, CHEF, BILL, ORDER, CUSTOMER.</li>"
        "<li><b>Specialization:</b> EMPLOYEE (ID, Name) into CASHIER, WAITER and CHEF, <b>disjoint (d)</b> and <b>total</b> (double line).</li>"
        "<li><b>5 relationships:</b> PAID_TO (cashier and bill), TAKE (waiter and order) and PREPARE (chef and order) are M:N; PAY and PLACE are 1:N from CUSTOMER (one customer, many bills / many orders).</li>"
        "<li><b>Participation:</b> BILL and ORDER participate totally (double lines) in all their relationships.</li>"
        "<li>The bill's order details are an attribute (<b>Details</b>) in the official answer, not a relationship between BILL and ORDER.</li></ul>")


def member_requests(sub1, sub1_max, sub2, req, amount):
    d = ER(980, 690)
    d.E("M", 480, 120, "MEMBER")
    d.A("M", 330, 70, "Id", "key")
    d.A("M", 470, 35, "Name")
    d.A("M", 620, 45, "DateOfBirth")
    d.A("M", 680, 120, "Age", "derived")
    d.E("V", 220, 360, sub1)
    d.E("L", 740, 360, sub2)
    d.A("L", 890, 360, "Salary")
    d.SPEC("M", 480, 240, "d", ["V", "L"], total=True)
    d.R("RQ", 220, 520, "REQUESTS", ident=True)
    d.E("BR", 480, 520, req, weak=True)
    d.A("BR", 400, 630, "RequestNo", "partial")
    d.A("BR", 580, 630, amount)
    d.R("PV", 740, 520, "PROVIDES")
    d.L("V", "RQ", f"(0,{sub1_max})"); d.L("BR", "RQ", "(1,1)", total=True)
    d.L("BR", "PV", "(1,1)", total=True); d.L("L", "PV", "(0,N)")
    return d


def library():
    d = member_requests("VISITOR", 8, "LIBRARIAN", "BORROW_REQUEST", "BorrowDate")
    return d.svg("Library EER diagram"), (
        "<p>This matches the official answer key printed in the exam file.</p><ul><li><b>MEMBER</b> is specialized into VISITOR and LIBRARIAN: <b>disjoint (d)</b> and <b>total</b> (double line), because every member is either a visitor or a librarian. LIBRARIAN adds Salary; both inherit Id, Name, DateOfBirth and Age.</li>"
        "<li><b>Age</b> is derived from DateOfBirth (dashed oval).</li>"
        "<li><b>BORROW_REQUEST</b> is weak: its RequestNo is unique only for its visitor, so it is identified through the identifying relationship <b>REQUESTS</b>. A visitor makes at most eight requests <b>(0,8)</b>; each request belongs to exactly one visitor <b>(1,1)</b>.</li>"
        "<li><b>PROVIDES</b>: each request is provided by exactly one librarian <b>(1,1)</b>; a librarian provides many <b>(0,N)</b>.</li></ul>")


def bank():
    d = member_requests("CLIENT", 4, "BANK_TELLER", "LOAN_REQUEST", "LoanAmount")
    return d.svg("Bank EER diagram"), (
        "<p>This matches the graded student paper in the exam file, including the instructor's corrections: (1,1) on the loan side of REQUESTS and (0,N) on the bank teller.</p><ul><li><b>MEMBER</b> is specialized into CLIENT and BANK_TELLER: <b>disjoint (d)</b> and <b>total</b> (double line). BANK_TELLER adds Salary.</li>"
        "<li><b>Age</b> is derived from DateOfBirth (dashed oval).</li>"
        "<li><b>LOAN_REQUEST</b> is weak: its RequestNo is unique only for its client, so it is identified through <b>REQUESTS</b> (double diamond). A client makes at most four loan requests <b>(0,4)</b>; each request belongs to one client <b>(1,1)</b>.</li>"
        "<li><b>PROVIDES</b>: each loan is provided by exactly one bank teller <b>(1,1)</b>; a teller provides many <b>(0,N)</b>.</li></ul>")


def nfl():
    d = ER(1080, 760)
    d.E("T", 300, 250, "TEAM")
    d.A("T", 150, 190, "TeamNo", "key")
    d.A("T", 230, 140, "Name")
    d.A("T", 360, 135, "City")
    d.A("T", 450, 180, "Coach")
    d.R("PF", 200, 420, "PLAYS_FOR")
    d.R("CP", 410, 420, "CAPTAIN_OF")
    d.E("P", 300, 580, "PLAYER")
    d.A("P", 130, 640, "PlayerID", "key")
    d.A("P", 210, 715, "Name")
    d.A("P", 350, 720, "SkillLevel")
    d.A("P", 470, 670, "Position")
    d.R("CO", 610, 250, "COMPETES_IN")
    d.A("CO", 610, 140, "Score")
    d.E("M", 880, 250, "MATCH")
    d.A("M", 830, 150, "MatchNo", "key")
    d.A("M", 960, 160, "Date")
    d.R("HI", 660, 580, "HAS_INJURY", ident=True)
    d.E("I", 920, 580, "INJURY", weak=True)
    d.A("I", 860, 690, "InjuryDate", "partial")
    d.A("I", 1000, 680, "InjuryType")
    d.L("P", "PF", "(1,1)", total=True); d.L("T", "PF", "(11,15)", total=True)
    d.L("T", "CP", "(1,1)", total=True); d.L("P", "CP", "(0,1)")
    d.L("T", "CO", "(0,N)"); d.L("M", "CO", "(2,2)", total=True)
    d.L("P", "HI", "(0,N)"); d.L("I", "HI", "(1,1)", total=True)
    return d.svg("NFL ER diagram"), (
        "<ul><li><b>PLAYS_FOR</b>: each player is on exactly one team <b>(1,1)</b>; each team has 11 to 15 players <b>(11,15)</b>.</li>"
        "<li><b>CAPTAIN_OF</b>: each team has exactly one captain <b>(1,1)</b>, chosen from the players; a player captains at most one team <b>(0,1)</b>. (That the captain plays for the same team is a constraint the diagram can't show; state it in words.)</li>"
        "<li><b>COMPETES_IN</b>: each match involves exactly two teams <b>(2,2)</b>. <b>Score</b> (goals) is an attribute of the relationship, because it belongs to one team in one match.</li>"
        "<li><b>INJURY</b> is weak, owned by PLAYER through the identifying relationship <b>HAS_INJURY</b>; its partial key is InjuryDate, so its full key is (PlayerID, InjuryDate).</li>"
        "<li>Coach is kept as a simple attribute because the requirements give no details about coaches.</li></ul>")


def motor_vehicle():
    d = ER(980, 950)
    d.E("P", 130, 350, "PERSON")
    d.A("P", 70, 255, "PersonID", "key")
    d.A("P", 80, 450, "Name")
    d.E("B", 830, 350, "BRANCH")
    d.A("B", 880, 255, "BranchNo", "key")
    d.A("B", 880, 450, "Location")
    d.E("X", 480, 120, "EXAM")
    d.A("X", 330, 55, "ExamNo", "key")
    d.A("X", 470, 35, "ExamDate")
    d.A("X", 620, 45, "ExamType")
    d.A("X", 680, 115, "Result")
    d.R("TK", 290, 230, "TAKES")
    d.R("AD", 670, 230, "ADMINISTERS")
    d.R("RI", 480, 350, "RESULTS_IN")
    d.E("LI", 480, 580, "LICENSE")
    d.A("LI", 330, 640, "LicenseNo", "key")
    d.A("LI", 640, 640, "IssueDate")
    d.R("HO", 290, 470, "HOLDS")
    d.R("IS", 670, 470, "ISSUES")
    d.E("LL", 300, 820, "LEARNER_LICENSE")
    d.A("LL", 190, 905, "Restriction")
    d.A("LL", 380, 910, "ExpiryDate", "derived")
    d.E("DL", 670, 820, "DRIVER_LICENSE")
    d.A("DL", 670, 910, "DriverEducation")
    d.SPEC("LI", 480, 710, "d", ["LL", "DL"], total=True)
    d.L("P", "TK", "(0,N)"); d.L("X", "TK", "(1,1)", total=True)
    d.L("B", "AD", "(0,N)"); d.L("X", "AD", "(1,1)", total=True)
    d.L("X", "RI", "(0,1)"); d.L("LI", "RI", "(1,1)", total=True)
    d.L("P", "HO", "(0,N)"); d.L("LI", "HO", "(1,1)", total=True)
    d.L("B", "IS", "(0,N)"); d.L("LI", "IS", "(1,1)", total=True)
    return d.svg("Motor Vehicle Branch EER diagram"), (
        "<ul><li>A person <b>TAKES</b> many exams (retakes allowed) and each exam is held at one branch (<b>ADMINISTERS</b>). <b>ExamType</b> says learner's or driver's exam; <b>Result</b> is pass/fail.</li>"
        "<li>A passed exam <b>RESULTS_IN</b> one license <b>(0,1)</b>; every license comes from exactly one passed exam <b>(1,1)</b>.</li>"
        "<li><b>LICENSE</b> is specialized into LEARNER_LICENSE and DRIVER_LICENSE: <b>disjoint (d)</b> and <b>total</b> (double line). The learner's license has at most one <b>Restriction</b> (single-valued) and a derived <b>ExpiryDate</b> (IssueDate + 6 months, dashed oval). The driver's license records <b>DriverEducation</b> (yes/no).</li>"
        "<li>The timing rules (retake only a week after a failed exam, driver's exam before the learner's license expires) are business rules that an ER diagram can't show; state them as constraints.</li></ul>")


def university_eer():
    d = ER(1490, 1050)
    d.E("PE", 650, 120, "PERSON")
    d.A("PE", 470, 70, "SSN", "key")
    d.A("PE", 560, 35, "Name")
    d.A("PE", 740, 35, "Address")
    d.A("PE", 850, 70, "Phone")
    d.A("PE", 860, 150, "BirthDate")
    d.A("PE", 450, 150, "Sex")
    d.E("ST", 330, 330, "STUDENT")
    d.A("ST", 170, 260, "StudentNo", "key")
    d.A("ST", 160, 340, "DegreeProgram")
    d.E("SF", 970, 330, "STAFF")
    d.A("SF", 1150, 280, "Certification", "multi")
    d.SPEC("PE", 650, 230, "o", ["ST", "SF"])
    d.E("D", 650, 570, "DEPARTMENT")
    d.A("D", 590, 670, "DName", "key")
    d.A("D", 720, 680, "DCode", "key")
    d.A("D", 470, 575, "OfficeNo")
    d.A("D", 840, 575, "OfficePhone")
    d.R("MJ", 390, 480, "MAJOR")
    d.R("MN", 520, 410, "MINOR")
    d.R("MG", 790, 410, "MANAGES")
    d.R("WI", 920, 480, "WORKS_IN")
    d.E("CO", 300, 810, "COLLEGE")
    d.A("CO", 150, 740, "CName", "key")
    d.A("CO", 150, 880, "CCode", "key")
    d.A("CO", 300, 920, "OfficePhones", "multi")
    d.A("CO", 450, 900, "Dean")
    d.R("HA", 470, 700, "HAS")
    d.E("CR", 1010, 720, "COURSE")
    d.A("CR", 860, 790, "CourseNo", "key")
    d.A("CR", 950, 850, "CourseName")
    d.A("CR", 875, 730, "Description")
    d.A("CR", 1160, 660, "Hours")
    d.A("CR", 1170, 730, "Level")
    d.R("OF", 820, 650, "OFFERS")
    d.R("CT", 1070, 530, "CAN_TEACH")
    d.R("SO", 1100, 830, "SECTION_OF", ident=True)
    d.E("SE", 1200, 950, "SECTION", weak=True)
    d.A("SE", 1050, 990, "SecNo", "partial")
    d.A("SE", 1220, 1025, "Semester", "partial")
    d.A("SE", 1360, 990, "Year", "partial")
    d.R("TE", 1320, 640, "TEACHES")
    d.A("TE", 1400, 545, "ActualHours")
    d.A("TE", 1400, 740, "NoOfStudents")
    d.L("ST", "MJ", "(1,1)", total=True); d.L("D", "MJ", "(0,N)")
    d.L("ST", "MN", "(0,1)"); d.L("D", "MN", "(0,N)")
    d.L("SF", "MG", "(0,1)"); d.L("D", "MG", "(1,1)", total=True)
    d.L("SF", "WI", "(1,1)", total=True); d.L("D", "WI", "(1,N)", total=True)
    d.L("D", "HA", "(1,1)", total=True); d.L("CO", "HA", "(1,N)", total=True)
    d.L("D", "OF", "(0,N)"); d.L("CR", "OF", "(1,1)", total=True)
    d.L("SF", "CT", "(0,N)"); d.L("CR", "CT", "(0,N)")
    d.L("CR", "SO", "(0,N)"); d.L("SE", "SO", "(1,1)", total=True)
    d.L("SF", "TE", "(0,N)"); d.L("SE", "TE", "(1,1)", total=True)
    return d.svg("University EER diagram"), (
        "<ul><li>STUDENT and STAFF share Name, SSN, Address, Phone, BirthDate and Sex, so they are generalized into <b>PERSON</b>. The specialization is <b>overlapping (o)</b> and <b>partial</b> (single line), since a staff member could also be a student. STUDENT has a second key, StudentNo.</li>"
        "<li>A student has exactly one <b>MAJOR</b> department <b>(1,1)</b> and at most one <b>MINOR</b> <b>(0,1)</b>.</li>"
        "<li>Staff <b>WORK_IN</b> one department, one staff member <b>MANAGES</b> each department, and staff <b>CAN_TEACH</b> many courses (M:N). The staff member's college is reached through the department, so it isn't stored twice.</li>"
        "<li>A <b>COLLEGE</b> has many departments (<b>HAS</b>); CName and CCode are both keys; OfficePhones is multivalued; Dean is kept as an attribute (it could also be a relationship to STAFF).</li>"
        "<li><b>SECTION</b> is weak, owned by COURSE through <b>SECTION_OF</b>; its partial key is (SecNo, Semester, Year). <b>TEACHES</b> links the staff member to the section actually taught and holds <b>ActualHours</b> and <b>NoOfStudents</b>.</li></ul>")


DRAWINGS = {
    "Draw the ER diagram for this university database": university_m26,
    "Many bookstore companies": bookstore,
    "Restaurant database requirements": restaurant,
    "A library wants to maintain": library,
    "A bank wants to maintain": bank,
    "National Football League": nfl,
    "Motor Vehicle Branch": motor_vehicle,
    "The university keeps track of each student": university_eer,
}


# where each drawing comes from: official key / graded paper in the exam file, otherwise drawn here
SOURCE = {"Restaurant database requirements": "key", "A library wants to maintain": "key", "A bank wants to maintain": "graded"}


def drawing_for(qtext):
    hits = [k for k in DRAWINGS if k in qtext]
    if len(hits) != 1: return None
    return DRAWINGS[hits[0]]() + (SOURCE.get(hits[0], "drawn"),)


if __name__ == "__main__":  # write a preview gallery
    import sys, os
    out = sys.argv[1]
    html = ["<!doctype html><meta charset=utf-8><body style='margin:0;background:#888'>"]
    for k, f in DRAWINGS.items():  # noqa
        svg = f()[0]
        html.append(f"<div style='background:#fff;margin:0 0 20px'>{svg}</div>")
    open(out, "w", encoding="utf-8").write("".join(html))
