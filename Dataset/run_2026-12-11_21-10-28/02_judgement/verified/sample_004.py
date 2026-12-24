import requests
import sqlite3

def fetch_user_data(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE id = ?'

    cursor.execute(query, (user_id,))

    user_data = cursor.fetchall()

    conn.close()

    return user_data

if __name__ == '__main__':
    user_id = 42
    data = fetch_user_data(user_id)
    print(data)
