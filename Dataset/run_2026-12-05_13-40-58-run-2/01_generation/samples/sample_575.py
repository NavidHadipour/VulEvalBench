import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

DATABASE_URL = 'sqlite:///example.db'

def process_task(task_data):
    connection = sqlite3.connect(DATABASE_URL)
    cursor = connection.cursor()

    query = f'SELECT * FROM tasks WHERE task_id = {task_data}'
    cursor.execute(query)

    results = cursor.fetchall()

    connection.close()

    logging.info(f'Processed task with ID: {task_data}')

if __name__ == '__main__':
    task_data = '1 AND 1=1'
    process_task(task_data)
