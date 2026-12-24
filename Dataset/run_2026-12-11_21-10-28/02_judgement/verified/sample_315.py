import requests
import sqlite3

def fetch_user_data(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE id = ?'

    cursor.execute(query, (user_id,))

    user_data = cursor.fetchone()

    conn.close()

    return user_data

user_id = 123
user_info = fetch_user_data(user_id)
print(user_info)
