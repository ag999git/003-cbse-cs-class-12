# display all novels, then search by the author
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="READERS")
cur = con.cursor()

# display all
cur.execute("SELECT * FROM NOVEL")
rows = cur.fetchall()
print("All novels:")
for row in rows:
    print(row[0], row[1], "by", row[2], "- copies:", row[3])
print("Number of novels:", len(rows))

# search
author = input("Author to search for: ")
query = "SELECT Title, Copies FROM NOVEL WHERE Author = %s"
cur.execute(query, (author,))
found = cur.fetchall()
if found == []:
    print("No novel by", author)
else:
    for row in found:
        print(row[0], "- copies:", row[1])
con.close()
