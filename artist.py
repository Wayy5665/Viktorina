import sqlite3
q1 = "SELECT count(*) FROM artists"
q2 = 'SELECT min("birth year") FROM artists'
q3 = 'SELECT name FROM artists WHERE "birth year" = ?'
conn = sqlite3.connect("Artists.db")
cursor = conn.cursor()
cursor.execute(q1)
data = cursor.fetchall()
cursor.execute(q2)
data = cursor.fetchall()
cursor.execute(q3, data[0])
data = cursor.fetchall()
print(data)
print(type(data))
print(type(data[0]))