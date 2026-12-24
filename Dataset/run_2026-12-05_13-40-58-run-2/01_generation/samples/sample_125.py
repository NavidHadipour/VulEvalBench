import requests
import sqlite3

def fetch_user_data(user_id):
    url = f'https://api.example.com/users/{user_id}'
    response = requests.get(url)
    if response.status_code == 200:
        user_data = response.json()
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
        user_data_from_db = cursor.fetchone()
        conn.close()
        return {**user_data, **user_data_from_db}
    else:
        return None
