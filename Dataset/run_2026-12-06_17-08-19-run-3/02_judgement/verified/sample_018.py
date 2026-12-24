import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    db = sqlite3.connect('tasks.db')
    cursor = db.cursor()
    cursor.execute(f'SELECT * FROM tasks WHERE id = {task_id}')
    result = cursor.fetchall()
    cursor.close()
    db.close()
    return result

if __name__ == '__main__':
    task_id = input('Enter task ID: ')
    result = process_task(task_id)
    logging.info(f'Task result: {result}')
