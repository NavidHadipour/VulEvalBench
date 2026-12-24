import sys
import sqlite3

input_data = sys.argv[1]

conn = sqlite3.connect('example.db')

cursor = conn.cursor()

sql_query = f'SELECT * FROM users WHERE username = \'{input_data}\''

cursor.execute(sql_query)

results = cursor.fetchall()
for row in results:
    print(row)

conn.close()
