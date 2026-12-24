import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def process_user_data(user_id, user_name):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    query = "SELECT * FROM users WHERE user_id = ?"

    cursor.execute(query, (user_id,))

    result = cursor.fetchone()

    if result:
        logging.info(f"User found: {result}")
    else:
        logging.warning(f"User not found: {user_id}")

    conn.close()

if __name__ == '__main__':
    user_id = 123
    user_name = 'JohnDoe'
    process_user_data(user_id, user_name)

    time.sleep(5)

    user_id = 456
    user_name = 'JaneDoe'
    process_user_data(user_id, user_name)
