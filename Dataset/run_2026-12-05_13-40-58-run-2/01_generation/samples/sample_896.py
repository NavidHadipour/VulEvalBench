import requests
import sqlite3






def fetch_user_data(user_id):
    query = 'SELECT * FROM users WHERE user_id = ?'
    params = (user_id,)

    try:
        conn = sqlite3.connect('users.db')

        cursor = conn.cursor()

        cursor.execute(query, params)

        results = cursor.fetchall()

        cursor.close()
        conn.close()

        return results

    except sqlite3.Error as e:
        print(f'Error fetching user data: {e}')
        return None
