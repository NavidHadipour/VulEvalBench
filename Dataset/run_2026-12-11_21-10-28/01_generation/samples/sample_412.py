import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    user_input = task_data['user_input']

    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()

    query = f"SELECT * FROM users WHERE username = '{user_input}'"

    cursor.execute(query)

    results = cursor.fetchall()

    for result in results:
        logging.info(result)

    conn.close()
