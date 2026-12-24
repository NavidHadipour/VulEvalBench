import sqlite3
import time

import logging
def process_task(task_id):
    logging.info(f'Processing task {task_id}...')

    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()

    query = 'SELECT * FROM tasks WHERE id = ?'

    cursor.execute(query, (task_id,))

    task_details = cursor.fetchone()

    logging.info(f'Task details: {task_details}')

    conn.close()

    time.sleep(2)

    logging.info(f'Task {task_id} processed successfully.')

if __name__ == '__main__':
    task_id = 123
    process_task(task_id)
