import logging
import time
import sqlite3

DATABASE = 'example.db'

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    with sqlite3.connect(DATABASE) as conn:
        conn.execute('INSERT INTO tasks (name, data) VALUES (?, ?)', (task_data['name'], task_data['data']))
        conn.commit()

if __name__ == '__main__':
    task_data = {
        'name': 'Process File',
        'data': 'file1.txt'
    }
    logging.info(f'Processing task: {task_data}')
    process_task(task_data)
