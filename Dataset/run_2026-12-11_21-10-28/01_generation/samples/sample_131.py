import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

DATABASE = 'example.db'

def process_task(task_data):
    logging.info(f'Processing task: {task_data}')

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM tasks WHERE task_id = ?', (task_data['id'],))

    results = cursor.fetchall()

    logging.info(f'Results: {results}')

    conn.close()

if __name__ == '__main__':
    task_data = {'id': 123}
    process_task(task_data)
