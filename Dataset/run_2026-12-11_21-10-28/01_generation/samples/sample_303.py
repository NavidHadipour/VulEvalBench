import requests
import sqlite3

DATABASE_URL = 'sqlite:///example.db'

def execute_query(query, params=None):
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()
    try:
        cursor.execute(query, params)
        results = cursor.fetchall()
        return results
    finally:
        conn.close()

def get_user_data(user_id):
    query = 'SELECT * FROM users WHERE id = ?'
    params = (user_id,)
    return execute_query(query, params)

user_id = 1
user_data = get_user_data(user_id)
print(user_data)
