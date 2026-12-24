import requests
import sqlite3

request_data = {'user': 'john_doe', 'password': 'secret123'}

conn = sqlite3.connect('database.db')

def execute_query(query, params):
    cursor = conn.cursor()
    cursor.execute(query, params)
    return cursor.fetchall()

user = request_data['user']
password = request_data['password']
query = f'SELECT * FROM users WHERE username = ? AND password = ?'

results = execute_query(query, (user, password))

for row in results:
    print(row)

conn.close()
