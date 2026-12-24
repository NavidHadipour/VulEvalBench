import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def insert_user_data(user_id, username):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    query = 'INSERT INTO users (user_id, username) VALUES (?, ?)'

    cursor.execute(query, (user_id, username))

    conn.commit()

    conn.close()

def process_user_task(user_id, username):
    logging.info(f'Processing task for user: {username}')

    time.sleep(2)

    insert_user_data(user_id, username)

    logging.info('Task completed successfully')

if __name__ == '__main__':
    user_id = 123
    username = 'john_doe'

    process_user_task(user_id, username)
