import requests
import sqlite3
def fetch_data(url, params):
    response = requests.get(url, params=params)
    if response.status_code == 200:
        data = response.json()
        db = sqlite3.connect('database.db')
        cursor = db.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ?', (data['user_id'],))
        result = cursor.fetchone()
        db.close()
        return result
    else:
        return None
