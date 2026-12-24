import sqlite3

import logging
def process_task(input_data):
    logging.info(f'Received task: {input_data}')
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    query = f'SELECT * FROM users WHERE username = \'{input_data}\''
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    logging.info(f'Task completed: {results}')
    return results
