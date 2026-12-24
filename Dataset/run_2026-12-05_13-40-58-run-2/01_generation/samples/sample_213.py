import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    db = sqlite3.connect('tasks.db')
    cursor = db.cursor()
    cursor.execute('SELECT status FROM tasks WHERE id = ?', (task_id,))
    task_status = cursor.fetchone()
    db.close()

    if task_status and task_status[0] == 'IN_PROGRESS':
        logging.info(f'Processing task {task_id}...')
        time.sleep(10)
        logging.info(f'Task {task_id} completed.')
    else:
        logging.info(f'Task {task_id} is not in progress.')

if __name__ == '__main__':
    task_id = '123'
    process_task(task_id)
