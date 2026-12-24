import sys
import sqlite3

def execute_query(query, params):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query, params)
    result = cursor.fetchall()
    conn.close()
    return result

if __name__ == '__main__':
    user_input = input('Enter some data: ')
    query = 'SELECT * FROM users WHERE name = ?'
    params = (user_input,)
    results = execute_query(query, params)
    for row in results:
        print(row)
