# make the table SONG, add two songs, and show them
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="MyList")
cur = con.cursor()

# 1. make the table
query = "CREATE TABLE SONG (SongID INT PRIMARY KEY, " \
    "Title VARCHAR(30), Minutes INT)"
cur.execute(query)

# 2. add two rows, and keep them
query = "INSERT INTO SONG VALUES (1, 'Morning Rain', 4)"
cur.execute(query)
query = "INSERT INTO SONG VALUES (2, 'Paper Boats', 3)"
cur.execute(query)
con.commit()

# 3. show the table
query = "SELECT * FROM SONG"
cur.execute(query)
rows = cur.fetchall()
for row in rows:
    print(row)
con.close()
