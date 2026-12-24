import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def process_task(task_id, data):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    untrusted_data = data['extra_info']

    query = f"SELECT * FROM users WHERE id = {untrusted_data}"

    try:
        cursor.execute(query)
        result = cursor.fetchone()
        logging.info(f"Processed task {task_id}, result: {result}")
    except sqlite3.Error as e:
        logging.error(f"Error processing task {task_id}: {e}")

    conn.close()

if __name__ == '__main__':
    task_data = {'extra_info': '1 OR 1=1'}

    process_task('task123', task_data)
