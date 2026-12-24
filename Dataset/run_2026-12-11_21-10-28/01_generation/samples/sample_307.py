import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

class Worker:
    def __init__(self, db_path):
        self.db_path = db_path

    def process_task(self, task):
        logging.info(f'Processing task: {task}')
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        query = f'SELECT * FROM tasks WHERE task_name = "{task}"'

        cursor.execute(query)
        results = cursor.fetchall()

        for result in results:
            logging.info(f'Result: {result}')

        conn.close()

if __name__ == '__main__':
    worker = Worker('example.db')
    worker.process_task('example_task')
