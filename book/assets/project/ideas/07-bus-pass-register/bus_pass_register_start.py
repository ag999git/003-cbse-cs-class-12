# Bus pass register: a start for the project (section 15.3)
# Steps 1 and 2 of the plan are done; the rest is your own work.
# The table BUSPASS of the database depot: run depot.sql in
# MySQL first. One row for each pass.
import mysql.connector

# ---- Step 1: issue a pass
def issue():
    """Add a pass to the table; MySQL refuses a number taken."""
    pass_no = input("Pass no (such as BP103): ").upper()
    name = input("Name: ")
    route = input("Route no: ")
    kind = input("Student or General: ").title()
    till = input("Valid till (YYYY-MM-DD): ")
    cur = con.cursor()
    try:
        cur.execute("INSERT INTO BUSPASS VALUES"
                    " (%s, %s, %s, %s, %s)",
                    (pass_no, name, route, kind, till))
        con.commit()                    # keep the new row
        print("Issued", pass_no)
    except mysql.connector.Error as e:  # a number taken, a bad date
        print("Not issued:", e.msg)

# ---- Step 2: the passes that have run out
def run_out():
    """The passes valid only till a day before the date typed."""
    day = input("Today's date (YYYY-MM-DD): ")
    cur = con.cursor()
    cur.execute("SELECT PassNo, Name, ValidTill FROM BUSPASS"
                " WHERE ValidTill < %s ORDER BY ValidTill", (day,))
    rows = cur.fetchall()
    print(len(rows), "passes have run out")
    for row in rows:
        print(row[0], row[1], row[2])

con = mysql.connector.connect(host="localhost", user="root",
                              password="your_password",
                              database="depot")
# ---- the menu: choice 2 is yours to write
while True:
    print("1 Issue  2 Renew  3 Passes run out  4 Exit")
    choice = input("Choice: ")
    if choice == "1":
        issue()
    elif choice == "3":
        run_out()
    elif choice == "2":
        print("Not written yet: this part is yours")
    elif choice == "4":
        break
    else:
        print("Choose 1 to 4")
con.close()
