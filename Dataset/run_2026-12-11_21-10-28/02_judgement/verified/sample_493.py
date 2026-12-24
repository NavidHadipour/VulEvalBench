import logging
import time
import sqlite3

def process_task(task_id):
    db_path = 'example.db'
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    query = 'SELECT * FROM tasks WHERE id = ?'
    cursor.execute(query, (task_id,))
    result = cursor.fetchone()
    if result:
        logging.info(f'Processing task {task_id}: {result}')
    else:
        logging.warning(f'Task {task_id} not found')
    conn.close()

if __name__ == '__main__':
    task_id = '12345'
    process_task(task_id)
