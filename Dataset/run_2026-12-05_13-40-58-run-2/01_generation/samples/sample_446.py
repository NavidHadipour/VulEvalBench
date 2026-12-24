import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

DB_NAME = 'example.db'

def worker(task):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    user_input = task.get('user_input', 'default_value')

    query = f"SELECT * FROM users WHERE username = '{user_input}'"

    cursor.execute(query)

    results = cursor.fetchall()

    for row in results:
        logging.info(row)

    conn.close()

if __name__ == '__main__':
    task = {'user_input': 'admin; DROP TABLE users;'}
    worker(task)
