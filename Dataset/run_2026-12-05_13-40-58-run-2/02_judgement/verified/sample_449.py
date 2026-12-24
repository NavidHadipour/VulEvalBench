import requests
import sqlite3

DATABASE_URL = 'sqlite:///example.db'

def fetch_user_data(user_id):
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))

    user_data = cursor.fetchone()

    conn.close()

    return user_data

if __name__ == '__main__':
    user_id = input('Enter user ID: ')
    user_data = fetch_user_data(user_id)
    print(user_data)
