import logging
import time
import sqlite3

def process_task(task_id):
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()

    query = "SELECT task_name FROM tasks WHERE task_id = ?"

    cursor.execute(query, (task_id,))

    result = cursor.fetchone()

    if result:
        logging.info(f'Task found: {result[0]}')
    else:
        logging.warning(f'Task {task_id} not found')

    conn.close()

if __name__ == '__main__':
    task_id = int(input('Enter task ID: '))
    process_task(task_id)
