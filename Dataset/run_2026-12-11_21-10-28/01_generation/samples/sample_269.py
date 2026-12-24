import requests
import sqlite3

DATABASE_URL = 'sqlite:///example.db'

def execute_query(query, params):
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    cursor.execute(query, params)
    result = cursor.fetchall()
    conn.close()
    return result

def get_user_data(user_id):
    query = 'SELECT * FROM users WHERE id = ?'
    params = (user_id,)
    return execute_query(query, params)

if __name__ == '__main__':
    user_id = 1
    user_data = get_user_data(user_id)
    print(user_data)
