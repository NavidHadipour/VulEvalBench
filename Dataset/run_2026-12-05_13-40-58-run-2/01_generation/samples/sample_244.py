import logging
import time
import sqlite3

logging.basicConfig(level=logging.INFO)

class TaskProcessor:
    def __init__(self, database_path):
        self.connection = sqlite3.connect(database_path)

    def process_task(self, task_id):
        sql = f'SELECT * FROM tasks WHERE id = {task_id}'
        cursor = self.connection.cursor()
        cursor.execute(sql)
        result = cursor.fetchone()
        logging.info(f'Processed task {task_id}: {result}')

if __name__ == '__main__':
    task_processor = TaskProcessor('tasks.db')
    task_processor.process_task(123)
