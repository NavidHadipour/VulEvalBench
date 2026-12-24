import logging
import time
import sqlite3

def execute_query(query, params):
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    cursor.execute(query, params)
    result = cursor.fetchall()
    conn.close()
    return result

def process_task(task_id):
    logging.info(f'Processing task {task_id}...')
    query = 'SELECT * FROM tasks WHERE id = ?'
    params = (task_id,)
    results = execute_query(query, params)
    if results:
        logging.info(f'Found task with ID {task_id} and results: {results}')
    else:
        logging.warning(f'No task found with ID {task_id}')
    time.sleep(2)

def main():
    task_id = 123
    process_task(task_id)

if __name__ == '__main__':
    main()
