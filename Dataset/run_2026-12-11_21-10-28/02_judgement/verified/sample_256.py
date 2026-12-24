import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()

    task_id = task_data['id']
    user_input = task_data['user_input']

    query = f"SELECT * FROM tasks WHERE task_id = {user_input}"

    cursor.execute(query)

    results = cursor.fetchall()

    logging.info(f'Processed task {task_id}: {results}')

    conn.close()

if __name__ == '__main__':
    task_data = {'id': 1, 'user_input': '1 OR 1=1'}
    process_task(task_data)

while True:
    task_data = {'id': 1, 'user_input': '1 OR 1=1'}
    process_task(task_data)
    time.sleep(1)
