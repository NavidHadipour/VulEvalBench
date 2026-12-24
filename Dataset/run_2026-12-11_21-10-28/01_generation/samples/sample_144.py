import requests
import sqlite3

def get_user_data(user_id):
    url = f'https://api.example.com/users/{user_id}'
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return data
    else:
        return None

def fetch_user_data(user_id):
    db_path = 'database.db'
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user_data = cursor.fetchone()
    conn.close()
    return user_data

def main(user_id):
    user_data = fetch_user_data(user_id)
    if user_data is not None:
        print(user_data)
    else:
        print('User not found')
