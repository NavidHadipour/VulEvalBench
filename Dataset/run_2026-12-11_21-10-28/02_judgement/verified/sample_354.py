import logging
import time
import sqlite3

def process_task(task_id):
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()

    sql_query = "SELECT task_name FROM tasks WHERE task_id = ?"

    try:
        cursor.execute(sql_query, (task_id,))

        result = cursor.fetchone()

        if result:
            task_name = result[0]
            logging.info(f'Processed task {task_id}: {task_name}')
        else:
            logging.warning(f'Task {task_id} not found')

    except sqlite3.Error as e:
        logging.error(f'Error processing task {task_id}: {e}')

    finally:
        cursor.close()
        conn.close()

if __name__ == '__main__':
    task_id = 123
    process_task(task_id)
    time.sleep(1)
