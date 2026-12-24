import logging
import time
import sqlite3

DATABASE_NAME = 'example.db'

logger = logging.getLogger('sql_worker')
logger.setLevel(logging.INFO)

def process_task(task_id):
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    logger.info(f'Processing task {task_id}...')

    cursor.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
    task = cursor.fetchone()

    if task:
        logger.info(f'Task {task_id} processed successfully.')
    else:
        logger.warning(f'Task {task_id} not found or failed to process.')

    logger.info(f'Task {task_id} completed.')

    cursor.close()
    conn.close()

if __name__ == '__main__':
    task_id = '123'
    process_task(task_id)
