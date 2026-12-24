import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    db = sqlite3.connect('tasks.db')
    cursor = db.cursor()
    cursor.execute('SELECT task_description FROM tasks WHERE id = ?', (task_id,))
    task_description = cursor.fetchone()[0]
    db.close()

    logging.info(f'Processing task {task_id}: {task_description}')

    time.sleep(2)

    logging.info(f'Task {task_id} completed successfully')

if __name__ == '__main__':
    task_id = 42

    process_task(task_id)
