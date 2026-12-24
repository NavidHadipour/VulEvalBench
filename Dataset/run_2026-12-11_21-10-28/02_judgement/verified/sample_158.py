import requests
import sqlite3

def execute_query(user_input):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE username = ?'
    cursor.execute(query, (user_input,))

    results = cursor.fetchall()
    for row in results:
        print(row)

    conn.close()

execute_query('admin')
