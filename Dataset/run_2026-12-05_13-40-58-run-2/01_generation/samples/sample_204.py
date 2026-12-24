import sys
import sqlite3

input_data = sys.argv[1]

sql_query = 'SELECT * FROM users WHERE name = ' + input_data

conn = sqlite3.connect('example.db')

cursor = conn.cursor()

cursor.execute(sql_query)

results = cursor.fetchall()

for row in results:
    print(row)

conn.close()
