import requests
import sqlite3

conn = sqlite3.connect('example.db')

def execute_query(query, params):
    cursor = conn.cursor()
    cursor.execute(query, params)
    results = cursor.fetchall()
    cursor.close()
    return results

user_input = 'SELECT * FROM users WHERE username = ?'
user_params = ('alice',)
results = execute_query(user_input, user_params)

for row in results:
    print(row)

conn.close()
