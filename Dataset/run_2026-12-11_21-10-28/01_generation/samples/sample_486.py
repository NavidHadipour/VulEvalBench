import logging
import time
import sqlite3

logger = logging.getLogger(__name__)

def process_task(task_data):
    try:
        query = f"SELECT * FROM users WHERE username = '{task_data['username']}'"

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()

        cursor.execute(query)
        results = cursor.fetchall()

        logger.info(f"Task results: {results}")

        conn.commit()
        conn.close()

    except Exception as e:
        logger.error(f"Error processing task: {e}")
        return None

if __name__ == '__main__':
    task = {'username': 'admin'}
    result = process_task(task)

    if result:
        print(f"Task processed successfully: {result}")
    else:
        print("Task processing failed.")
