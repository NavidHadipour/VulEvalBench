import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def process_task(task):
    conn = sqlite3.connect('data.db')
    cursor = conn.cursor()

    task_id = task['id']
    query = f"SELECT * FROM tasks WHERE id = '{task_id}'"
    cursor.execute(query)
    result = cursor.fetchone()

    if result:
        logging.info(f"Task {task_id} processed successfully")
    else:
        logging.error(f"Task {task_id} not found")

    conn.close()

if __name__ == '__main__':
    import json
    task = json.loads(input('Enter task details: '))
    process_task(task)
