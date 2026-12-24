import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

DB_PATH = 'example.db'

def initialize_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, description TEXT)')
    conn.commit()
    conn.close()

def consume_task(task_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(f'SELECT * FROM tasks WHERE id = {task_id}')
    task = cursor.fetchone()
    conn.close()
    return task

def worker_loop():
    while True:
        task_id = input('Enter task ID: ')
        task = consume_task(task_id)
        if task:
            logger.info(f'Processing task: {task}')
        else:
            logger.info('No task found')
        time.sleep(1)

if __name__ == '__main__':
    initialize_db()
    worker_loop()
