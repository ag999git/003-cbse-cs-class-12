# Report cards: a start for the project (section 15.3)
# Steps 1 and 2 of the plan are done; the rest is your own work.
# The table MARKS of the database school: run school.sql in MySQL
# first. One row for each student, a column for each subject.
import mysql.connector

# ---- Step 1 is in MySQL: the table, and the SELECT of a card
# ---- Step 2: the report card of one roll number
def report_card():
    """The total, the percentage and the grade of a student."""
    roll = input("Roll number: ")
    cur = con.cursor()
    cur.execute("SELECT Name, English, Maths, CS FROM MARKS"
                " WHERE Roll = %s", (roll,))
    row = cur.fetchone()                # None: no such roll number
    if row is None:
        print("No such roll number")
    else:
        total = row[1] + row[2] + row[3]
        percent = round(total / 3, 1)
        if percent >= 90:               # grades: an example only
            grade = "A"
        elif percent >= 75:
            grade = "B"
        elif percent >= 60:
            grade = "C"
        else:
            grade = "D"
        print(row[0], "Total:", total, "Per cent:", percent,
              "Grade:", grade)

con = mysql.connector.connect(host="localhost", user="root",
                              password="your_password",
                              database="school")
# ---- the menu: choices 1 and 3 are yours to write
while True:
    print("1 Add a student  2 Report card  3 Averages  4 Exit")
    choice = input("Choice: ")
    if choice == "2":
        report_card()
    elif choice in ("1", "3"):
        print("Not written yet: this part is yours")
    elif choice == "4":
        break
    else:
        print("Choose 1 to 4")
con.close()
