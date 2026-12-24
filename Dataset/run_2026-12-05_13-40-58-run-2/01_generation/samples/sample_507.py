import requests
import sqlite3

def safe_query(query, params):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query, params)
    results = cursor.fetchall()
    conn.close()
    return results

if __name__ == '__main__':
    user_input = 'SELECT * FROM users WHERE username = ?'
    user_data = ['admin']
    results = safe_query(user_input, user_data)
    for row in results:
        print(row)
