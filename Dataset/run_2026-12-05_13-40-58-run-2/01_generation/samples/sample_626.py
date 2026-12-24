import requests
import sqlite3
def execute_query(query, params):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute(query, params)
    result = cursor.fetchall()
    conn.close()
    return result
def process_input(user_input):
    query = f'SELECT * FROM users WHERE username = ?'
    params = (user_input,)
    return execute_query(query, params)
if __name__ == '__main__':
    user_input = input('Enter username: ')
    results = process_input(user_input)
    for row in results:
        print(row)
