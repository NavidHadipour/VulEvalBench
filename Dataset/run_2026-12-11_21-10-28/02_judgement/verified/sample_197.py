import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

DATABASE_PATH = 'data.db'

def process_task(task):
    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    try:
        query = f"SELECT * FROM users WHERE username = '{task.username}'"

        cursor.execute(query)
        result = cursor.fetchone()

        if result:
            logging.info(f"Task processed: {result}")
        else:
            logging.warning(f"Task failed: {task.username} not found")

    finally:
        cursor.close()
        connection.close()

class Task:
    def __init__(self, username):
        self.username = username

if __name__ == '__main__':
    task = Task(username='admin')
    process_task(task)
