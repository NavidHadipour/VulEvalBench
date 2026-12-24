import requests
import sqlite3

def get_user_info(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = 'SELECT name, email FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))
    user_info = cursor.fetchone()
    conn.close()
    return user_info

if __name__ == '__main__':
    user_id = 1
    user_info = get_user_info(user_id)
    print(user_info)
