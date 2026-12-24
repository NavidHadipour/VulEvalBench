import requests
import sqlite3

def fetch_user(user_id):
    url = f'https://api.example.com/users/{user_id}'
    response = requests.get(url)
    if response.status_code == 200:
        user = response.json()
        db_connection = sqlite3.connect('users.db')
        cursor = db_connection.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
        user_from_db = cursor.fetchone()
        if user_from_db:
            user.update(user_from_db)
        db_connection.close()
        return user
    else:
        return None
