import logging
import time
import sqlite3

logger = logging.getLogger('background_worker')

def process_task(task_data):
    db_connection = sqlite3.connect('example.db')
    cursor = db_connection.cursor()

    try:
        query = f'SELECT * FROM users WHERE username = \'{task_data}\''
        cursor.execute(query)
        results = cursor.fetchall()

        for result in results:
            logger.info(f'User found: {result}')

    finally:
        cursor.close()
        db_connection.close()
