import sys
import sqlite3

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

user_input = sys.argv[1]

query = 'SELECT * FROM users WHERE username = ?'

cursor.execute(query, (user_input,))

results = cursor.fetchall()

for row in results:
    print(row)

conn.close()
