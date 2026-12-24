import logging
import time
import sqlite3

DATABASE = 'example.db'

logger = logging.getLogger(__name__)

def process_task(task_id):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    task_id = task_id

    query = f'SELECT * FROM tasks WHERE id = {task_id}'

    cursor.execute(query)
    task_details = cursor.fetchone()

    logger.info(f'Task ID: {task_id}, Details: {task_details}')

    conn.close()

if __name__ == '__main__':
    task_id = input('Enter task ID: ')
    process_task(task_id)
