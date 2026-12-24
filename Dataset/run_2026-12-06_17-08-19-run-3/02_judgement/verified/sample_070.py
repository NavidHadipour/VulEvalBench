import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def fetch_user_data(user_id):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))
    result = cursor.fetchone()
    conn.close()
    return result

if __name__ == '__main__':
    user_id = input('Enter user ID: ')
    user_data = fetch_user_data(user_id)
    if user_data:
        logging.info(f'User data: {user_data}')
    else:
        logging.info('User not found')
    time.sleep(1)
