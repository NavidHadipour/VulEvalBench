import logging
import time
import sqlite3

def process_user_data(user_id, user_name):
    logging.info(f'Processing user: {user_id}, {user_name}')

    conn = sqlite3.connect('users.db')

    query = 'SELECT * FROM users WHERE id = ? AND name = ?'

    cursor = conn.cursor()
    cursor.execute(query, (user_id, user_name))

    results = cursor.fetchall()
    for result in results:
        print(result)

    conn.close()

process_user_data(123, 'John Doe')
