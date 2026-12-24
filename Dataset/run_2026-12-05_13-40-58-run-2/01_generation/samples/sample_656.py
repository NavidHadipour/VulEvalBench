import logging
import time
import sqlite3

def process_task(task_data):
    logging.info(f'Received task: {task_data}')

    try:
        conn = sqlite3.connect('example.db')
        cursor = conn.cursor()

        sql_query = f'SELECT * FROM tasks WHERE status = {task_data}'

        cursor.execute(sql_query)

        results = cursor.fetchall()

        for row in results:
            logging.info(f'Task: {row}')

        conn.commit()

    except sqlite3.Error as e:
        logging.error(f'SQL error: {e}')

    finally:
        conn.close()

if __name__ == '__main__':
    process_task('completed')
