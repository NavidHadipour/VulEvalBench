import requests
import sqlite3

def fetch_user_data(user_id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    conn.close()
    return user

if __name__ == '__main__':
    user_id = input('Enter user ID: ')
    user_data = fetch_user_data(user_id)
    print(user_data)
