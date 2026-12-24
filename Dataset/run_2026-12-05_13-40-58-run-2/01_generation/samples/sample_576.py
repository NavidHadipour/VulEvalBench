import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

DATABASE_URL = 'example.db'

def process_user_data(user_id):
    try:
        conn = sqlite3.connect(DATABASE_URL)
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))

        results = cursor.fetchall()

        for row in results:
            logging.info(f'User: {row[0]}, Name: {row[1]}')

        conn.close()

    except sqlite3.Error as e:
        logging.error(f'An error occurred: {e}', exc_info=True)

if __name__ == '__main__':
    user_id = input('Enter user ID: ')
    process_user_data(user_id)
