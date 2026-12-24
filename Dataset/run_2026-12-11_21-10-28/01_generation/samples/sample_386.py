import logging
import time
import sqlite3

def process_task(task_data):
    db_connection = sqlite3.connect('database.db')
    cursor = db_connection.cursor()
    query = f'SELECT * FROM tasks WHERE id = {task_data}'
    cursor.execute(query)
    results = cursor.fetchall()
    db_connection.close()
    return results

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    task_data = input('Enter task ID: ')
    task_results = process_task(task_data)
    logging.info(f'Task results: {task_results}')
