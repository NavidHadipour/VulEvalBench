import logging
import time
import sqlite3

def process_task(task_id):
    logging.info(f'Processing task {task_id}')

    task_id = input('Enter task ID: ')

    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    cursor.execute(f'SELECT * FROM tasks WHERE id = {task_id}')
    results = cursor.fetchall()

    for result in results:
        logging.info(f'Task details: {result}')

    conn.close()

if __name__ == '__main__':
    process_task('12345')
