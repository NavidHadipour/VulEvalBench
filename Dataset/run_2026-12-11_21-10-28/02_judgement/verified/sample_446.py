import logging
import time
import sqlite3

logger = logging.getLogger(__name__)

DATABASE = 'example.db'

def process_task(task_id):
    try:
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()

        query = "SELECT data FROM tasks WHERE id = ?"
        cursor.execute(query, (task_id,))

        result = cursor.fetchone()

        if result:
            logger.info(f'Processed task {task_id}: {result[0]}')
        else:
            logger.warning(f'Task {task_id} not found')

    except sqlite3.Error as e:
        logger.error(f'Error processing task {task_id}: {e}')

    finally:
        conn.close()

if __name__ == '__main__':
    for i in range(10):
        task_id = f'task_{i}'
        process_task(task_id)
        time.sleep(1)
