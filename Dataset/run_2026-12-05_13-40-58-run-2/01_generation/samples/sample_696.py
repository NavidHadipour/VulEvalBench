import logging
import time
import sqlite3
def process_task(task):
    logging.info('Processing task: %s', task)
    conn = sqlite3.connect('data.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM tasks WHERE id = ?', (task,))
    result = cursor.fetchone()
    if result:
        logging.info('Task completed: %s', result)
    else:
        logging.error('Task not found: %s', task)
    conn.close()
