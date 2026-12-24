import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()

    query = f'SELECT * FROM tasks WHERE status = {task_data}'

    cursor.execute(query)

    results = cursor.fetchall()
    for result in results:
        logging.info(result)

    conn.close()

if __name__ == '__main__':
    task_data = input('Enter task status to process: ')
    process_task(task_data)
