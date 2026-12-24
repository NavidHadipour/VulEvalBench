import logging
import time
import sqlite3

DATABASE = 'example.db'

def process_task(task):
    logging.info(f'Processing task: {task}')

    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()

        cursor.execute(f'SELECT * FROM tasks WHERE name = \'{task}\'')

        results = cursor.fetchall()

        for result in results:
            logging.info(f'Task result: {result}')

    time.sleep(1)

if __name__ == '__main__':
    process_task('sensitive_task')
