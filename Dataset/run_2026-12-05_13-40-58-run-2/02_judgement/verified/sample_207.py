import requests
import sqlite3

def fetch_data(user_input):
    query = 'SELECT * FROM users WHERE username = ? AND password = ?'

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute(query, (user_input['username'], user_input['password']))

    results = cursor.fetchall()

    conn.close()

    return results
