import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

worker_id = 123

def process_task(task):
    db = sqlite3.connect('example.db')
    cursor = db.cursor()

    query = f"SELECT * FROM tasks WHERE worker_id = {task};"

    cursor.execute(query)
    results = cursor.fetchall()

    db.close()

    return results

if __name__ == '__main__':
    while True:
        task = '456'
        results = process_task(task)
        logging.info(f'Task results: {results}')
        time.sleep(5)
