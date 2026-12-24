import logging
import time
import sqlite3
def process_user_data(user_id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE user_id = ?', (user_id,))
    user_data = cursor.fetchone()
    conn.close()
    return user_data

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    logging.info('Processing user data...')
    user_id = input('Enter user ID: ')
    user_data = process_user_data(user_id)
    logging.info('User data processed: %s', user_data)
    time.sleep(2)
    logging.info('Completed processing.')
