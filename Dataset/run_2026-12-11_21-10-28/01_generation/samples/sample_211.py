import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    db_name = '/path/to/database.db'
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    query = 'SELECT * FROM users WHERE username = ' + task_data
    cursor.execute(query)

    results = cursor.fetchall()

    logging.info(results)

    cursor.close()
    conn.close()
