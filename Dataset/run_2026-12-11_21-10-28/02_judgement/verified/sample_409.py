import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    user_id = task_data.get('user_id', 0)
    query = 'SELECT * FROM users WHERE id = ?'
    cursor.execute(query, (user_id,))

    results = cursor.fetchall()
    logging.info('Processed task with user ID: %s, Results: %s', user_id, results)

    conn.close()

if __name__ == '__main__':
    task_data = {'user_id': 123}

    process_task(task_data)
