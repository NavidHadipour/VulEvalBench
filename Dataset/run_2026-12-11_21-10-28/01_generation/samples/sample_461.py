import requests
import sqlite3

def fetch_user_details(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    query = 'SELECT name, email FROM users WHERE id = ?'

    cursor.execute(query, (user_id,))

    result = cursor.fetchone()

    conn.close()

    return result

user_id = input('Enter user ID: ')
user_details = fetch_user_details(user_id)
print(user_details)
