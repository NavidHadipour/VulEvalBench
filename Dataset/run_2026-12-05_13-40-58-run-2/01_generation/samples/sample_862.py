import requests
import sqlite3

def fetch_user_data(user_id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))
    user_data = cursor.fetchone()
    conn.close()
    return user_data
