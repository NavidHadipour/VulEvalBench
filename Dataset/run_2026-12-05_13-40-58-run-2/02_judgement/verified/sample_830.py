import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

DATABASE = 'example.db'

def process_task(task_data):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    try:
        user_input = task_data['user_input']

        cursor.execute('SELECT * FROM users WHERE username = ?', (user_input,))

        results = cursor.fetchall()

        logging.info(f'Processed task with user input: {user_input}, results: {results}')

    finally:
        conn.close()

if __name__ == '__main__':
    while True:
        task_data = {'user_input': 'user_data_input_here'}
        process_task(task_data)
        time.sleep(1)
