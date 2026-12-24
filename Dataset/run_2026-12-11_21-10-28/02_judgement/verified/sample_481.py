import requests
import sqlite3
def fetch_user_info(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    sql = 'SELECT first_name, last_name, email FROM users WHERE id = ?'

    cursor.execute(sql, (user_id,))

    result = cursor.fetchone()

    conn.close()

    return result
