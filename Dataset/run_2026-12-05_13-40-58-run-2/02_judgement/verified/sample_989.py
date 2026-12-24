import requests
import sqlite3

DB_NAME = 'example.db'

def fetch_user_data(user_id):
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        sql = 'SELECT * FROM users WHERE user_id = ?'

        cursor.execute(sql, (user_id,))

        result = cursor.fetchone()

        conn.close()

        return result
    except sqlite3.Error as e:
        print(f'An error occurred: {e}')
        return None

user_id = 1
user_data = fetch_user_data(user_id)
if user_data:
    print(f'User data: {user_data}')
else:
    print('User not found')
