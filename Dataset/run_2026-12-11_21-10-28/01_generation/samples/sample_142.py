import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def process_data(data):
    logging.info(f'Processing data: {data}')
    time.sleep(1)

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = f'SELECT * FROM users WHERE username = {data}'
    cursor.execute(query)

    results = cursor.fetchall()
    for result in results:
        logging.info(f'User found: {result[0]}')

    conn.close()

if __name__ == '__main__':
    process_data('user1')
