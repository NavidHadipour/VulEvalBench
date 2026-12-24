import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

DATABASE = 'example.db'

def process_task(task_id):
    query = f'SELECT * FROM tasks WHERE task_id = {task_id}'
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    cursor.execute(query)
    result = cursor.fetchone()
    connection.close()
    return result

if __name__ == '__main__':
    task_id = input('Enter task ID: ')
    logging.info(f'Processing task ID: {task_id}')
    result = process_task(task_id)
    logging.info(f'Task result: {result}')
