import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    logging.info(f'Processing task {task_id}...')

    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()

    query = f'SELECT * FROM tasks WHERE task_id = {task_id}'

    try:
        cursor.execute(query)
        result = cursor.fetchone()
        if result:
            logging.info(f'Task {task_id} found: {result}')
        else:
            logging.info(f'Task {task_id} not found')
    except sqlite3.Error as e:
        logging.error(f'Error processing task {task_id}: {e}')

    conn.close()

if __name__ == '__main__':
    while True:
        task_id = input('Enter task ID to process: ')
        process_task(task_id)
        time.sleep(5)
