import requests
import sqlite3

def fetch_user_data(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))

    user = cursor.fetchone()

    conn.close()

    return user

user_id = '123'
user = fetch_user_data(user_id)
print(user)
