import sys
import sqlite3

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

user_input = sys.argv[1]

query = f'SELECT * FROM users WHERE username = \'{user_input}\''
cursor.execute(query)

results = cursor.fetchall()
for row in results:
    print(row)

conn.close()
