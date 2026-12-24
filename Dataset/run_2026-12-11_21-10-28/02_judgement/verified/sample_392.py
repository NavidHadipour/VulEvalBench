import requests
import sqlite3

def fetch_user_data(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE user_id = ?'

    cursor.execute(query, (user_id,))

    results = cursor.fetchall()

    conn.close()

    return results
