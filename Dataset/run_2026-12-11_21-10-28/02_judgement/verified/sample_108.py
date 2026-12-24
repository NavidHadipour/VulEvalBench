import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def process_message(message):
    logging.info(f'Received message: {message}')

    user_id = message.get('user_id')
    if user_id is None:
        logging.error('Invalid message format: user_id missing')
        return

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE user_id = ?'

    try:
        cursor.execute(query, (user_id,))

        results = cursor.fetchall()

        logging.info(f'User {user_id} found: {results}')

    except sqlite3.Error as e:
        logging.error(f'SQL error: {e}')

    finally:
        conn.close()

if __name__ == '__main__':
    process_message({'user_id': 123})
