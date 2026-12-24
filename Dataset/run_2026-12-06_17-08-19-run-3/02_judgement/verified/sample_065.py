import sys
import sqlite3

conn = sqlite3.connect('example.db')
cursor = conn.cursor()

user_input = sys.argv[1]
sql_query = f'SELECT * FROM users WHERE name = \'{user_input}\''
cursor.execute(sql_query)
results = cursor.fetchall()

for row in results:
    print(row)

cursor.close()
conn.close()
