import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

DATABASE = 'data.db'

def process_task(task_id):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
    task = cursor.fetchone()
    conn.close()

    if task:
        logging.info(f'Processing task {task_id}: {task}')
    else:
        logging.warning(f'Task {task_id} not found')

if __name__ == '__main__':
    while True:
        time.sleep(1)
        process_task(12345)
