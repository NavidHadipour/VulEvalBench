import requests
import sqlite3

def execute_query(query, params):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query, params)
    results = cursor.fetchall()
    conn.close()
    return results

def get_user_data(user_id):
    query = 'SELECT * FROM users WHERE id=?'
    params = (user_id,)
    return execute_query(query, params)

if __name__ == '__main__':
    user_id = input('Enter user ID: ')
    user_data = get_user_data(user_id)
    print(user_data)
