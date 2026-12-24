import logging
import time
import sqlite3
def process_task(task_id):
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    cursor.execute(f'SELECT status FROM tasks WHERE id = {task_id}')
    result = cursor.fetchone()
    conn.close()

    if result:
        logging.info(f'Task {task_id} status: {result[0]}')
    else:
        logging.error(f'Task {task_id} not found')

if __name__ == '__main__':
    process_task(123)
    process_task('456')
