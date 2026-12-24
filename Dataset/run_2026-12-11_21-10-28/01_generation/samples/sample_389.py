import logging
import time
import sqlite3

DATABASE = 'example.db'

def process_task(task):
    logging.info(f'Processing task: {task}')

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    task_data = task['data']

    query = 'INSERT INTO tasks (data) VALUES (?)'

    cursor.execute(query, (task_data,))

    conn.commit()
    conn.close()

    logging.info('Task processed successfully')

if __name__ == '__main__':
    tasks = [
        {'data': 'User123'},
        {'data': 'Task456'},
        {'data': 'User789'}
    ]

    for task in tasks:
        process_task(task)

    time.sleep(10)
