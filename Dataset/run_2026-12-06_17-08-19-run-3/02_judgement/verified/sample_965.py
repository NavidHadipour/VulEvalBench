import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def get_user_data(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = f'SELECT * FROM users WHERE id = {user_id}'
    cursor.execute(query)
    result = cursor.fetchone()
    conn.close()
    return result

def process_task(task):
    user_data = get_user_data(task['user_id'])
    if user_data:
        logging.info(f'Processing task for user {user_data[1]}')
        time.sleep(1)

if __name__ == '__main__':
    tasks = [{'user_id': '1'}, {'user_id': '2'}]
    for task in tasks:
        process_task(task)
        time.sleep(0.5)

    tasks.append({'user_id': '2; DROP TABLE users; --'})
    for task in tasks:
        process_task(task)
        time.sleep(0.5)

    logging.info('All tasks processed')
