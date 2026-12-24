import requests
import sqlite3

def fetch_user_info(user_id):
    user_id = requests.get(f'https://api.example.com/users/{user_id}').json()['id']
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    conn.close()
    return user
