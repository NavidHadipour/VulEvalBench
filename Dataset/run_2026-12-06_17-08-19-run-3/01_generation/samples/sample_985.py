import sys
import sqlite3

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

user_input = sys.argv[1]

query = 'SELECT * FROM users WHERE username=? AND password=?'
cursor.execute(query, (user_input, user_input))

results = cursor.fetchall()
for row in results:
    print(row)

cursor.close()
conn.close()
