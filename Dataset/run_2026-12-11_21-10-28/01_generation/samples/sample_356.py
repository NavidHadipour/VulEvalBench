import requests
import sqlite3
def fetch_user_data(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    try:
        sql_query = "SELECT * FROM users WHERE id = ?"
        cursor.execute(sql_query, (user_id,))
        user_data = cursor.fetchone()
        return user_data
    finally:
        conn.close()
