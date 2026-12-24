import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

DB_PATH = 'example.db'

def process_task(task_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    query = 'SELECT * FROM tasks WHERE id = ?'
    cursor.execute(query, (task_id,))

    tasks = cursor.fetchall()

    if tasks:
        logging.info(f'Processed task {task_id}: {tasks[0]}')
    else:
        logging.warning(f'Task {task_id} not found')

    conn.close()

if __name__ == '__main__':
    task_id = input('Enter task ID to process: ')
    process_task(task_id)
