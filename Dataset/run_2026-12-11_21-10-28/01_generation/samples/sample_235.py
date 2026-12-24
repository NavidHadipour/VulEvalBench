import logging
import time
import sqlite3

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

DATABASE = '/path/to/database.db'

def process_task(task_id):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    query = "SELECT * FROM tasks WHERE id = ?"
    cursor.execute(query, (task_id,))

    task = cursor.fetchone()

    if task:
        logger.info(f'Processing task {task_id}: {task[0]}')
    else:
        logger.warning(f'Task {task_id} not found')

    conn.commit()
    conn.close()

if __name__ == '__main__':
    task_id = 123
    process_task(task_id)
