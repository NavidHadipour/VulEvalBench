import sys
import sqlite3

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

user_input = sys.argv[1]

cursor.execute('SELECT * FROM users WHERE username=?', (user_input,))

results = cursor.fetchall()
for row in results:
    print(row)

cursor.close()
conn.close()
