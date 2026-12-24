import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    logging.info(f'Received task: {task_data}')

    query = task_data

    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()

    logging.info(f'Processed task: {task_data}, Results: {results}')

if __name__ == '__main__':
    process_task('SELECT * FROM users WHERE id = 1')
    process_task('SELECT * FROM users WHERE id = 2')
    process_task('SELECT * FROM users WHERE id = 3')
