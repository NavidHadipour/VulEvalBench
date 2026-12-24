import requests
import sqlite3

def execute_query(query, params):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query, params)
    result = cursor.fetchall()
    conn.close()
    return result

if __name__ == '__main__':
    input_data = 'user_input_here'
    query = 'SELECT * FROM users WHERE username = ?'
    params = (input_data,)
    results = execute_query(query, params)
    for row in results:
        print(row)
