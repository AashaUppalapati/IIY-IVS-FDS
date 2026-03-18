import sqlite3

conn = sqlite3.connect("test.db")
cursor = conn.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS students(id INT, name TEXT)")
cursor.execute("INSERT INTO students VALUES(1,'Ajay')")

conn.commit()

for row in cursor.execute("SELECT * FROM students"):
    print(row)

conn.close()
