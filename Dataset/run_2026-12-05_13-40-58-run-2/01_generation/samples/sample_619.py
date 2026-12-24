import requests
import sqlite3

def execute_query(query, params):
    conn = sqlite3.connect('my_database.db')
    cursor = conn.cursor()
    cursor.execute(query, params)
    results = cursor.fetchall()
    conn.close()
    return results

if __name__ == '__main__':
    user_input = 'John Doe'
    query = 'SELECT * FROM users WHERE username = ?'
    params = (user_input,)
    results = execute_query(query, params)
    print(results)
