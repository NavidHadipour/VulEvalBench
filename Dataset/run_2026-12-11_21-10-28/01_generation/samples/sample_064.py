import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    query = f'SELECT * FROM tasks WHERE id = {task_id}'
    cursor.execute(query)
    results = cursor.fetchall()

    conn.close()

    return results
