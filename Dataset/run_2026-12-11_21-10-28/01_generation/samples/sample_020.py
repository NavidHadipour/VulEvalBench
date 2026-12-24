import logging
import time
import sqlite3

DATABASE = 'example.db'

def process_message(message):
    logging.info(f'Received message: {message}')

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute(f'SELECT * FROM users WHERE username = "{message}"')

    cursor.execute('SELECT * FROM users WHERE username = ?', (message,))

    results = cursor.fetchall()
    for row in results:
        print(row)

    logging.info(f'Processed results: {results}')

    connection.close()

if __name__ == '__main__':
    process_message('admin')
