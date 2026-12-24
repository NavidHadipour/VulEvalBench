import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

DB_FILE = 'database.db'

def process_task(task_id):
    try:
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()

        query = f'SELECT * FROM tasks WHERE id = {task_id}'
        cursor.execute(query)

        results = cursor.fetchall()

        for result in results:
            logging.info(f'Task ID: {result[0]}, Description: {result[1]}')

        conn.close()

    except sqlite3.Error as e:
        logging.error(f'Error processing task: {e}')

if __name__ == '__main__':
    task_id = input('Enter task ID: ')
    process_task(task_id)
