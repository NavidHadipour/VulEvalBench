import sys
import sqlite3

conn = sqlite3.connect('example.db')

def execute_query(query, params):
    cursor = conn.cursor()
    cursor.execute(query, params)
    results = cursor.fetchall()
    cursor.close()
    return results

user_input = sys.argv[1]

query = 'SELECT * FROM users WHERE username = ?'
params = (user_input,)

results = execute_query(query, params)

if results:
    for row in results:
        print(row)
else:
    print('No results found')
