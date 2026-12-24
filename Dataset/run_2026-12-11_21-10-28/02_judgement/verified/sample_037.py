import logging
import time
import sqlite3

def process_user_data(user_id):
    logging.info(f'Processing user data for user ID {user_id}')

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))

    result = cursor.fetchone()
    if result:
        logging.info('User data processed successfully')
        process_data(result)
    else:
        logging.warning('No user data found for user ID {user_id}')

    cursor.close()
    conn.close()


def process_data(data):
    logging.info('Processing data')

    print(data)


if __name__ == '__main__':
    user_id = 123
    process_user_data(user_id)

    time.sleep(5)
    logging.info('Background task completed')
