import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

DATABASE = 'database.db'

def process_user_data(user_id, user_name):
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    query = 'SELECT * FROM users WHERE user_id = ? AND user_name = ?'
    cursor.execute(query, (user_id, user_name))
    user = cursor.fetchone()
    connection.close()
    return user

if __name__ == '__main__':
    user_id = 123
    user_name = 'John Doe'
    user = process_user_data(user_id, user_name)
    logging.info(f'User processed: {user}')
    time.sleep(1)
