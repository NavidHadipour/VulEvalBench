import requests
import sqlite3

def get_user_data(user_id):
    url = 'https://api.example.com/user/' + user_id
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        conn = sqlite3.connect('users.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ?', (data['id'],))
        user_data = cursor.fetchone()
        conn.close()
        return user_data
    else:
        return None
