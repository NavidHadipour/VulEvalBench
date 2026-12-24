import logging
import time
import sqlite3

def process_user_data(user_id):
    logging.info(f'Processing user ID: {user_id}')

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))

    user_data = cursor.fetchone()

    logging.info(f'User data for ID {user_id}: {user_data}')

    conn.close()

if __name__ == '__main__':
    for user_id in [101, 202, 303]:
        process_user_data(user_id)
        time.sleep(2)
